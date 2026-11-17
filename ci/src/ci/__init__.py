"""Build and verification CI for the CTF challenge archive.

Every challenge with a challenge.toml is exposed through two collections:

* ``builds``: challenges with status build|verify; check ``build`` builds
  the challenge image(s).
* ``verifications``: challenges with status verify; check ``verify`` runs
  every solver with status=verify and asserts the flag in its output.

Select with e.g. ``dagger check --ci-build=events/2020/...`` or
``dagger check --check=verify``.
"""

from __future__ import annotations

import asyncio
import json
import posixpath
import re
import shlex
import time

import dagger

from dagger import check, collection, field, function, get, keys, object_type
from dagger_clients.core import (
    BuildArg,
    Container,
    Directory,
    ExistsType,
    ReturnType,
    Service,
    Workspace,
    core,
)

from .models import ChallengeSpec, ManifestError, SolverConfig, parse_challenge

MANIFEST_GLOB = "events/*/*/*/challenge.toml"
SOLVER_BASE = "ci/images/solver"
CHALLENGE_MOUNT = "/work"
TARGET_HOST = "target"
LIVECTF_CONFIG = "/home/livectf/.config.toml"
HANDOUT_MOUNT = "/handout"
UNPACK_IMAGE = "alpine:3.22"
ARCHIVE_SUFFIXES = (".tar.gz", ".tgz", ".tar.xz", ".tar", ".zip")
UNPACK_SCRIPT = r"""
find . -type f | while read -r f; do
  d=$(dirname "$f")
  case "$f" in
    *.tar.gz|*.tgz|*.tar.xz|*.tar) tar -xf "$f" -C "$d" ;;
    *.zip) unzip -qo "$f" -d "$d" ;;
  esac
done
"""


async def load_spec(root: Directory, path: str) -> ChallengeSpec:
    manifest, readme = await asyncio.gather(
        root.file(f"{path}/challenge.toml").contents(),
        root.file(f"{path}/README.md").contents(),
    )
    return parse_challenge(manifest, readme, path)


async def load_all(root: Directory) -> list[ChallengeSpec | ManifestError]:
    paths = sorted(p.removesuffix("/challenge.toml") for p in await root.glob(MANIFEST_GLOB))

    async def one(path: str):
        try:
            return await load_spec(root, path)
        except ManifestError as e:
            e.path = path  # type: ignore[attr-defined]
            return e

    return list(await asyncio.gather(*(one(p) for p in paths)))


def _readable(path: str, err: dagger.QueryError) -> AssertionError:
    """Condense an engine error: drop opaque object IDs, keep stderr tail."""
    msg = re.sub(r"\w+@[A-Za-z0-9+/=]{40,}", "<id>", err.error.message)
    msg = re.sub(r"(load xxh3:\w+: inputs: )+", "", msg)
    if isinstance(err, dagger.ExecError):
        tail = "\n".join((err.stderr or err.stdout).splitlines()[-30:])
        return AssertionError(f"{path}: `{shlex.join(err.command)}` exited {err.exit_code}\n{tail}")
    return AssertionError(f"{path}: {msg}")


def _has_build(spec: ChallengeSpec) -> bool:
    """Whether the build check applies. status=build always does, so a
    manifest with nothing to build is reported rather than skipped."""
    if spec.status == "build":
        return True
    return spec.status == "verify" and bool(
        spec.build or spec.sidecars or any(s.image for s in spec.verify_solvers)
    )


def _path_of(item: ChallengeSpec | ManifestError) -> str:
    return item.path  # type: ignore[union-attr]


class Runner:
    """Builds containers and services for one challenge."""

    def __init__(self, root: Directory, spec: ChallengeSpec):
        self.root = root
        self.spec = spec
        self.source = root.directory(spec.path)

    # --- images -----------------------------------------------------------

    def _docker_build(self, build, extra_args: dict[str, str] | None = None) -> Container:
        args = {**build.args, **(extra_args or {})}
        return self.source.directory(build.context).docker_build(
            dockerfile=build.dockerfile,
            target=build.target,
            build_args=[BuildArg(name=k, value=v) for k, v in sorted(args.items())],
        )

    def image(self) -> Container:
        spec = self.spec
        if spec.build is None:
            raise ManifestError(f"{spec.path}: no [build] section")
        extra = {}
        kind, _, name = spec.flag_options.inject.partition(":")
        if kind == "build-arg":
            extra[name] = spec.flag
        ctr = self._docker_build(spec.build, extra)
        if kind == "env":
            ctr = ctr.with_env_variable(name, spec.flag)
        if spec.flag_options.livectf:
            config = f"[qualifiers]\nflag = {json.dumps(spec.flag)}\n"
            ctr = ctr.with_new_file(LIVECTF_CONFIG, config, permissions=0o440, owner="root:flag")
        return ctr

    def target_service(self, instance: str) -> Service:
        spec = self.spec
        svc = spec.service
        assert svc is not None
        ctr = self.image().with_env_variable("CI_INSTANCE", instance)
        for k, v in sorted(svc.env.items()):
            ctr = ctr.with_env_variable(k, v)
        for path, contents in sorted(svc.files.items()):
            ctr = ctr.with_new_file(path, contents)
        for sidecar in self.sidecars(instance).items():
            ctr = ctr.with_service_binding(*sidecar)
        ctr = ctr.with_exposed_port(svc.port)
        # A session-wide hostname so sidecars can call back to the primary
        # (the solver still reaches it as TARGET_HOST). Binding the primary into
        # a sidecar would form a dependency cycle, which Dagger forbids.
        if svc.command:
            s = ctr.as_service(args=svc.command, insecure_root_capabilities=svc.privileged)
        else:
            s = ctr.as_service(use_entrypoint=True, insecure_root_capabilities=svc.privileged)
        return s.with_hostname(svc.name)

    def sidecars(self, instance: str) -> dict[str, Service]:
        out = {}
        for sc in self.spec.sidecars:
            ctr = self._docker_build(sc.build).with_env_variable("CI_INSTANCE", instance)
            for k, v in sorted(sc.env.items()):
                ctr = ctr.with_env_variable(k, v)
            svc = ctr.with_exposed_port(sc.port).as_service(
                use_entrypoint=True, insecure_root_capabilities=sc.privileged
            )
            # Same session-wide hostname so other services (and the primary) can
            # reach this sidecar by name, not only the solver's binding.
            out[sc.name] = svc.with_hostname(sc.name)
        return out

    def solver_image(self, solver: SolverConfig) -> Container:
        if solver.image:
            dockerfile = f"{self.spec.path}/{solver.image}"
            context, _, name = dockerfile.rpartition("/")
            return self.root.directory(context).docker_build(dockerfile=name)
        if solver.base_image:
            return core().container().from_(solver.base_image)
        return self.root.directory(SOLVER_BASE).docker_build()

    def solver_files(self, solver: SolverConfig) -> Directory:
        """The solver's own files; never the whole challenge directory."""
        src = self.source.directory(solver.dir)
        if not solver.files and solver.dir not in ("", "."):
            return src
        out = core().directory()
        for f in solver.files:
            out = out.with_file(f, src.file(f))
        return out

    async def handout(self) -> Directory:
        """The files players get: handout.files plus files from the image."""
        spec = self.spec
        out = core().directory()
        for f in spec.handout.files:
            f = f.rstrip("/")
            if await self.source.exists(f, expected_type=ExistsType.DIRECTORY_TYPE):
                out = out.with_directory(f, self.source.directory(f))
            else:
                out = out.with_file(f, self.source.file(f))
        if spec.build is not None:
            image = self.image()
            if spec.handout.container_path:
                out = out.with_directory(".", image.directory(spec.handout.container_path))
            for f in spec.handout.container_files:
                out = out.with_file(f.rsplit("/", 1)[-1], image.file(f))
        return out

    async def solver_handout(self) -> Directory:
        """The handout with any archives unpacked next to them, as a player would."""
        handout = await self.handout()
        names = await handout.glob("**/*")
        if not any(n.endswith(ARCHIVE_SUFFIXES) for n in names):
            return handout
        return (
            core()
            .container()
            .from_(UNPACK_IMAGE)
            .with_directory("/h", handout)
            .with_workdir("/h")
            .with_exec(["sh", "-c", UNPACK_SCRIPT])
            .directory("/h")
        )

    # --- verification -----------------------------------------------------

    def _template(self, solver: SolverConfig) -> dict[str, str]:
        svc = self.spec.service
        if svc is None:
            return {}
        scheme = svc.protocol if svc.protocol != "tcp" else "http"
        host, port = TARGET_HOST, str(svc.port)
        return {"host": host, "port": port, "url": f"{scheme}://{host}:{port}"}

    async def run_solver(self, solver: SolverConfig) -> str:
        """Run one solver; return its combined output. Raises on missing flag.

        The first attempt may be a cache hit. A failed attempt is retried
        with a fresh nonce (new target instance, no cache), so a flaky or
        cached failure is never the final word.
        """
        nonce = ""
        for attempt in range(solver.retries + 1):
            try:
                return await self._attempt(solver, nonce)
            except AssertionError:
                if attempt == solver.retries:
                    raise
                nonce = str(time.time_ns())
        raise AssertionError("unreachable")

    async def _attempt(self, solver: SolverConfig, nonce: str) -> str:
        spec = self.spec
        values = self._template(solver)
        workdir = posixpath.normpath(f"{CHALLENGE_MOUNT}/{solver.dir}")
        ctr = self.solver_image(solver).with_directory(workdir, self.solver_files(solver)).with_workdir(workdir)
        if nonce:
            ctr = ctr.with_env_variable("CI_ATTEMPT", nonce)
        if spec.archetype == "service":
            instance = f"{spec.path}#{solver.name}#{nonce}"
            ctr = ctr.with_service_binding(TARGET_HOST, self.target_service(instance))
            for name, svc in self.sidecars(instance).items():
                ctr = ctr.with_service_binding(name, svc)
            for k, v in values.items():
                ctr = ctr.with_env_variable(k.upper(), v)
        handout = await self.solver_handout()
        ctr = ctr.with_directory(HANDOUT_MOUNT, handout)
        if solver.handout_path:
            ctr = ctr.with_directory(posixpath.normpath(posixpath.join(workdir, solver.handout_path)), handout)
        ctr = (
            ctr.with_env_variable("PYTHONUNBUFFERED", "1")
            .with_env_variable("PWNLIB_NOTERM", "1")
            .with_env_variable("TERM", "dumb")
        )
        for k, v in sorted(solver.env.items()):
            ctr = ctr.with_env_variable(k, v)

        def template(arg: str) -> str:
            # Replace only {host}/{port}/{url}; leave other braces (e.g. a flag
            # like SSM{...} passed as an argv argument) untouched.
            for k, v in values.items():
                arg = arg.replace("{" + k + "}", v)
            return arg

        script = shlex.join(template(a) for a in solver.entrypoint)
        if solver.stdin:
            feed = f"printf %s {shlex.quote(solver.stdin)}; sleep {solver.stdin_hold}"
            if solver.stdin_delay:
                feed = f"sleep {solver.stdin_delay}; {feed}"
            script = f"({feed}) | {script}"
        if solver.localhost_port and spec.service is not None:
            fwd = f"socat TCP-LISTEN:{solver.localhost_port},fork,reuseaddr TCP:{TARGET_HOST}:{spec.service.port} & sleep 1; "
            script = fwd + script
        run = ctr.with_exec(
            ["timeout", str(solver.timeout), "sh", "-c", script],
            expect=ReturnType.ANY,
            insecure_root_capabilities=solver.privileged,
        )
        out, err, code = await asyncio.gather(run.stdout(), run.stderr(), run.exit_code())
        output = out + err
        tail = "\n".join(output.splitlines()[-40:])
        if solver.success == "exit":
            if code != 0:
                raise AssertionError(f"[{spec.path} / {solver.name}] exit code {code}. Output tail:\n{tail}")
            return output
        expected = solver.expect or spec.flag
        if expected not in output:
            raise AssertionError(
                f"[{spec.path} / {solver.name}] {expected!r} not found (exit code {code}"
                f"{', timed out' if code == 124 else ''}). Output tail:\n{tail}"
            )
        return output


# --- collection items -------------------------------------------------------


@object_type
class Build:
    path: str = field()
    root: Directory = field()

    @function
    @check
    async def build(self) -> None:
        """Build the challenge image and any sidecar images."""
        spec = await load_spec(self.root, self.path)
        runner = Runner(self.root, spec)
        targets = []
        if spec.build is not None:
            targets.append(runner.image())
        targets += [runner._docker_build(sc.build) for sc in spec.sidecars]
        targets += [runner.solver_image(s) for s in spec.solvers if s.status == "verify" and s.image]
        if not targets:
            raise ManifestError(f"{spec.path}: status={spec.status} but nothing to build")
        try:
            await asyncio.gather(*(t.sync() for t in targets))
        except dagger.QueryError as e:
            raise _readable(spec.path, e) from None


    @function
    async def exec(self, args: list[str], privileged: bool = False) -> str:
        """Debug helper: run a command in the challenge image, return output."""
        spec = await load_spec(self.root, self.path)
        ctr = Runner(self.root, spec).image().with_exec(
            args, expect=ReturnType.ANY, insecure_root_capabilities=privileged
        )
        out, err, code = await asyncio.gather(ctr.stdout(), ctr.stderr(), ctr.exit_code())
        return f"{out}{err}\n[exit code {code}]\n"


@object_type
class Verification:
    path: str = field()
    root: Directory = field()

    @function
    @check
    async def verify(self) -> None:
        """Run every status=verify solver and assert the flag."""
        spec = await load_spec(self.root, self.path)
        runner = Runner(self.root, spec)
        solvers = spec.verify_solvers
        results = await asyncio.gather(*(runner.run_solver(s) for s in solvers), return_exceptions=True)
        failures = [
            _readable(f"{spec.path} / {s.name}", r) if isinstance(r, dagger.QueryError) else r
            for s, r in zip(solvers, results)
            if isinstance(r, BaseException)
        ]
        if failures:
            raise AssertionError(
                f"{len(failures)}/{len(solvers)} solvers failed:\n\n" + "\n\n".join(str(f) for f in failures)
            )

    @function
    async def solve(self, solver: str) -> str:
        """Run a single solver (any status) and return its output."""
        spec = await load_spec(self.root, self.path)
        match = [s for s in spec.solvers if s.name == solver]
        if not match:
            raise ValueError(f"{spec.path}: no solver named {solver!r}")
        return await Runner(self.root, spec).run_solver(match[0])


@collection
@object_type
class Builds:
    root: Directory = field()
    paths: list[str] = keys()

    @get
    @function
    def challenge(self, path: str) -> Build:
        return Build(path=path, root=self.root)


@collection
@object_type
class Verifications:
    root: Directory = field()
    paths: list[str] = keys()

    @get
    @function
    def challenge(self, path: str) -> Verification:
        return Verification(path=path, root=self.root)


# --- entrypoint ---------------------------------------------------------------


@object_type
class Ci:
    root: Directory = field()

    @classmethod
    def create(cls, ws: Workspace) -> Ci:
        # gitignore stays off: nested challenge .gitignore files list real
        # challenge files (e.g. compiled binaries).
        return cls(
            root=ws.directory(
                "/",
                exclude=["**/.git", "**/.dagger", "**/__pycache__", "ci/sdk", "ci/clients", "ci/src", "dist"],
            )
        )

    @function
    async def builds(self) -> Builds:
        """Challenges with images to build (status build, verify with images, or broken manifests)."""
        items = await load_all(self.root)
        paths = [_path_of(i) for i in items if isinstance(i, ManifestError) or _has_build(i)]
        return Builds(root=self.root, paths=paths)

    @function
    async def verifications(self) -> Verifications:
        """Challenges with status verify."""
        items = await load_all(self.root)
        paths = [i.path for i in items if isinstance(i, ChallengeSpec) and i.status == "verify"]
        return Verifications(root=self.root, paths=paths)

    @function
    @check
    async def manifests(self) -> None:
        """All challenge.toml manifests parse, and every challenge has one."""
        items = await load_all(self.root)
        errors = [str(i) for i in items if isinstance(i, ManifestError)]
        have = {_path_of(i) for i in items}
        readmes = {p.removesuffix("/README.md") for p in await self.root.glob("events/*/*/*/README.md")}
        errors += [f"{p}: missing challenge.toml" for p in sorted(readmes - have)]
        if errors:
            raise ManifestError("\n".join(errors))

    @function
    async def report(self) -> str:
        """Markdown table of every challenge's CI status."""
        rows = ["| Challenge | Status | Archetype | Solvers | Reason |", "|---|---|---|---|---|"]
        for item in await load_all(self.root):
            if isinstance(item, ManifestError):
                rows.append(f"| {_path_of(item)} | **invalid** | | | {item} |")
                continue
            solvers = ", ".join(f"{s.name}:{s.status}" for s in item.solvers)
            rows.append(f"| {item.path} | {item.status} | {item.archetype} | {solvers} | {item.reason} |")
        return "\n".join(rows) + "\n"

    @function
    async def export_handouts(self) -> Directory:
        """Collect player handouts of every built challenge into one tree."""
        out = core().directory()
        for item in await load_all(self.root):
            if isinstance(item, ManifestError) or item.status not in ("build", "verify"):
                continue
            handout = await Runner(self.root, item).handout()
            out = out.with_directory(item.path.removeprefix("events/"), handout)
        return out
