"""challenge.toml manifest model.

Identity metadata (title, event, year, category, tags) comes from the
challenge README front-matter; challenge.toml only carries CI settings.
"""

from __future__ import annotations

import posixpath
import re
import tomllib
from dataclasses import dataclass, field

import yaml

STATUSES = ("verify", "build", "manual", "unsupported")
SOLVER_STATUSES = ("verify", "manual", "unsupported")
ARCHETYPES = ("service", "offline", "custom")
PROTOCOLS = ("tcp", "http", "https")

FRONT_MATTER_RE = re.compile(r"^---\n(.*?\n)---\n", re.DOTALL)


class ManifestError(ValueError):
    pass


@dataclass(frozen=True)
class BuildConfig:
    context: str = "."
    dockerfile: str = "Dockerfile"
    target: str = ""
    args: dict[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class ServiceConfig:
    # Session-wide hostname other services use to reach the primary. The solver
    # always reaches it as TARGET_HOST ("target") too.
    name: str = "target"
    port: int = 1337
    protocol: str = "tcp"
    privileged: bool = False
    env: dict[str, str] = field(default_factory=dict)
    command: list[str] = field(default_factory=list)
    # Files the hosting platform would provide (path -> contents), e.g.
    # kCTF's /kctf/pow/pow.conf.
    files: dict[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class SidecarConfig:
    name: str
    port: int
    build: BuildConfig
    privileged: bool = False
    env: dict[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class FlagOptions:
    # LiveCTF: overwrite /home/livectf/.config.toml with a qualifiers-mode
    # config so the image's own ./submitter prints the CI flag.
    livectf: bool = False
    # Pass the flag into the challenge as build-arg:NAME or env:NAME.
    inject: str = ""


@dataclass(frozen=True)
class HandoutConfig:
    # Paths in the challenge directory.
    files: list[str] = field(default_factory=list)
    # A directory / individual files inside the built challenge image.
    container_path: str = ""
    container_files: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class SolverConfig:
    name: str
    status: str = "manual"
    reason: str = ""
    # Mounted at /work/<dir>: the whole dir, or only `files` (relative to dir)
    # when given. A solver at the challenge root (dir ".") gets only its
    # `files`, so the flag and non-handout source never reach it.
    dir: str = "."
    files: list[str] = field(default_factory=list)
    entrypoint: list[str] = field(default_factory=list)
    image: str = ""
    # Registry image to run the solver in, instead of the shared base.
    base_image: str = ""
    timeout: int = 300
    localhost_port: int = 0
    privileged: bool = False
    env: dict[str, str] = field(default_factory=dict)
    # Lines fed to the solver's stdin (e.g. "./submitter" for solvers that end
    # in an interactive shell), stdin_delay seconds after start (so a server
    # can't swallow them before the shell is up); stdin is held open
    # stdin_hold seconds after.
    stdin: str = ""
    stdin_delay: int = 0
    stdin_hold: int = 10
    # Success marker to look for in the output; defaults to the flag. Use
    # for checkers that take the flag as input and print e.g. "Correct!".
    expect: str = ""
    # "output": pass when the expect string / flag is in the output.
    # "exit": pass on exit code 0 (healthchecks that assert internally).
    success: str = "output"
    # The handout is always mounted at /handout; this also places it where a
    # solver expects it (relative to the solver dir, or absolute).
    handout_path: str = ""
    # Extra uncached attempts after a failure (flaky exploits, load).
    retries: int = 1


@dataclass(frozen=True)
class FrontMatter:
    title: str
    event: str
    year: int
    category: str
    tags: list[str]


@dataclass(frozen=True)
class ChallengeSpec:
    path: str
    meta: FrontMatter
    status: str
    reason: str
    archetype: str
    flag: str
    flag_options: FlagOptions
    build: BuildConfig | None
    service: ServiceConfig | None
    sidecars: list[SidecarConfig]
    handout: HandoutConfig
    solvers: list[SolverConfig]

    @property
    def verify_solvers(self) -> list[SolverConfig]:
        return [s for s in self.solvers if s.status == "verify"]


def _table(data: dict, key: str, path: str) -> dict:
    value = data.get(key, {})
    if not isinstance(value, dict):
        raise ManifestError(f"{path}: [{key}] must be a table")
    return value


def _str_map(value, what: str) -> dict[str, str]:
    if not isinstance(value, dict):
        raise ManifestError(f"{what} must be a table")
    return {str(k): str(v) for k, v in value.items()}


def _choice(value: str, allowed: tuple[str, ...], what: str) -> str:
    if value not in allowed:
        raise ManifestError(f"{what} = {value!r}, expected one of {', '.join(allowed)}")
    return value


def _build(raw: dict) -> BuildConfig:
    return BuildConfig(
        context=str(raw.get("context", ".")),
        dockerfile=str(raw.get("dockerfile", "Dockerfile")),
        target=str(raw.get("target", "")),
        args=_str_map(raw.get("args", {}), "build.args"),
    )


def parse_front_matter(readme: str, path: str) -> FrontMatter:
    m = FRONT_MATTER_RE.match(readme)
    if not m:
        raise ManifestError(f"{path}/README.md: missing YAML front-matter")
    data = yaml.safe_load(m.group(1)) or {}
    missing = [k for k in ("title", "event", "year", "category") if k not in data]
    if missing:
        raise ManifestError(f"{path}/README.md: front-matter lacks {', '.join(missing)}")
    return FrontMatter(
        title=str(data["title"]),
        event=str(data["event"]),
        year=int(data["year"]),
        category=str(data["category"]),
        tags=[str(t) for t in data.get("tags") or []],
    )


def parse_challenge(manifest: str, readme: str, path: str) -> ChallengeSpec:
    where = f"{path}/challenge.toml"
    try:
        data = tomllib.loads(manifest)
    except tomllib.TOMLDecodeError as e:
        raise ManifestError(f"{where}: {e}") from e

    status = _choice(str(data.get("status", "manual")), STATUSES, f"{where}: status")
    archetype = _choice(str(data.get("archetype", "service")), ARCHETYPES, f"{where}: archetype")
    flag = str(data.get("flag", ""))

    build = _build(_table(data, "build", where)) if "build" in data else None
    if status in ("build", "verify") and archetype == "service" and build is None:
        build = BuildConfig()

    service = None
    if archetype == "service":
        svc = _table(data, "service", where)
        service = ServiceConfig(
            name=str(svc.get("name", "target")),
            port=int(svc.get("port", 1337)),
            protocol=_choice(str(svc.get("protocol", "tcp")), PROTOCOLS, f"{where}: service.protocol"),
            privileged=bool(svc.get("privileged", False)),
            env=_str_map(svc.get("env", {}), f"{where}: service.env"),
            command=[str(a) for a in svc.get("command", [])],
            files=_str_map(svc.get("files", {}), f"{where}: service.files"),
        )

    sidecars = []
    for raw in data.get("services", []):
        if "name" not in raw or "port" not in raw:
            raise ManifestError(f"{where}: [[services]] entries need name and port")
        sidecars.append(
            SidecarConfig(
                name=str(raw["name"]),
                port=int(raw["port"]),
                build=_build(raw),
                privileged=bool(raw.get("privileged", False)),
                env=_str_map(raw.get("env", {}), f"{where}: services.env"),
            )
        )

    fo = _table(data, "flag_options", where)
    flag_options = FlagOptions(livectf=bool(fo.get("livectf", False)), inject=str(fo.get("inject", "")))
    if flag_options.inject and not re.match(r"^(build-arg|env):\w+$", flag_options.inject):
        raise ManifestError(f"{where}: flag_options.inject must be build-arg:NAME or env:NAME")

    ho = _table(data, "handout", where)
    handout = HandoutConfig(
        files=[str(f) for f in ho.get("files", [])],
        container_path=str(ho.get("container_path", "")),
        container_files=[str(f) for f in ho.get("container_files", [])],
    )

    solvers = []
    names = set()
    for raw in data.get("solvers", []):
        name = str(raw.get("name", ""))
        if not name or name in names:
            raise ManifestError(f"{where}: every [[solvers]] entry needs a unique name (got {name!r})")
        names.add(name)
        solver = SolverConfig(
            name=name,
            status=_choice(str(raw.get("status", "manual")), SOLVER_STATUSES, f"{where}: solvers.{name}.status"),
            reason=str(raw.get("reason", "")),
            dir=str(raw.get("dir", ".")),
            files=[str(f) for f in raw.get("files", [])],
            entrypoint=[str(a) for a in raw.get("entrypoint", [])],
            image=str(raw.get("image", "")),
            base_image=str(raw.get("base_image", "")),
            timeout=int(raw.get("timeout", 300)),
            localhost_port=int(raw.get("localhost_port", 0)),
            privileged=bool(raw.get("privileged", False)),
            env=_str_map(raw.get("env", {}), f"{where}: solvers.{name}.env"),
            stdin=str(raw.get("stdin", "")),
            stdin_delay=int(raw.get("stdin_delay", 0)),
            stdin_hold=int(raw.get("stdin_hold", 10)),
            expect=str(raw.get("expect", "")),
            success=_choice(str(raw.get("success", "output")), ("output", "exit"), f"{where}: solvers.{name}.success"),
            handout_path=str(raw.get("handout_path", "")),
            retries=int(raw.get("retries", 1)),
        )
        for rel in [solver.dir, *solver.files]:
            if posixpath.isabs(rel) or posixpath.normpath(rel).startswith(".."):
                raise ManifestError(f"{where}: solver {name}: {rel!r} must be inside the challenge directory")
        if solver.image and posixpath.dirname(posixpath.normpath(solver.image)) in ("", "."):
            raise ManifestError(f"{where}: solver {name}: image must be in a subdirectory (its build context)")
        if solver.image and solver.base_image:
            raise ManifestError(f"{where}: solver {name}: set image or base_image, not both")
        if solver.status == "verify" and not solver.entrypoint:
            raise ManifestError(f"{where}: solver {name} needs an entrypoint")
        if solver.status == "verify" and solver.success == "output" and not (solver.expect or flag):
            raise ManifestError(f"{where}: solver {name} needs a flag or expect string")
        solvers.append(solver)

    if status == "verify" and not any(s.status == "verify" for s in solvers):
        raise ManifestError(f"{where}: status=verify requires at least one solver with status=verify")

    return ChallengeSpec(
        path=path,
        meta=parse_front_matter(readme, path),
        status=status,
        reason=str(data.get("reason", "")),
        archetype=archetype,
        flag=flag,
        flag_options=flag_options,
        build=build,
        service=service,
        sidecars=sidecars,
        handout=handout,
        solvers=solvers,
    )
