# Design Document: Dagger-Based CTF Challenge Archive Build & Verification System

## 1. Overview & Goals

### Context

Maintaining a multi-year Capture The Flag (CTF) challenge archive presents an engineering trade-off between reproducibility and authoring flexibility. Strictly hermetic build systems (such as Bazel) struggle with standard CTF `Dockerfile` workflows (`apt-get`, arbitrary compiler toolchains, `nsjail` wrappers), while ad-hoc shell scripts suffer from bitrot, lack of caching, and unverified exploits.

This document specifies a build, artifact-generation, and continuous verification architecture built on **Dagger** and **TOML** configuration files.

### Primary Goals

* **Native Container & `Dockerfile` Support:** Execute standard multi-stage `Dockerfile` builds via BuildKit without rewriting challenge build steps into a custom DSL.
* **Convention-over-Configuration:** Allow 80–90% of challenges (`pwn`, `web`, `rev`, `crypto`) to be onboarded using only a `Dockerfile`, a `solve.py` script, and a minimal `challenge.toml` manifest.
* **Zero-Friction Escape Hatches:** Support complex challenges (e.g., QEMU kernel environments, multi-container internal networks, custom solver dependencies) without bloating the shared schema.
* **Granular Caching & Selective Execution:** Lazily ingest only the subtrees required for the selected challenges, enabling fast local iteration and PR-scoped CI runs.
* **Standard-Library Configuration Parsing:** Standardize on TOML (`dagger.toml`, `challenge.toml`) to leverage Python’s built-in `tomllib` with zero external schema-parsing dependencies.

### Non-Goals

* Replacing runtime CTF deployment platforms (e.g., kCTF, CTFd, or Kubernetes cluster operators), though the container images and handout archives produced by this system serve as direct inputs to them.

---

## 2. System Architecture

The system uses a **Hub-and-Spoke Workspace Architecture** anchored by a root `dagger.toml` workspace file.

1. **Workspace Layer (`dagger.toml`):** Registers the central CI orchestrator module (`ci`) as the workspace entrypoint alongside any standalone modules created for bespoke challenges.
2. **Lazy Discovery & Ingestion:** When invoked, the central `ci` module queries the workspace (`dagger.Workspace`) for `challenge.toml` manifests. Files and directories are pulled into the Dagger Engine lazily per challenge (`ws.directory(path)`), ensuring edits to one challenge never invalidate the build cache of unrelated challenges.
3. **Archetype Dispatch & Escape Hatches:** Each challenge is routed through a three-tier customization model:
* **Tier 0 (Standard Archetypes):** Built-in runners (`pwn`, `web`, `static`) handle image builds, ephemeral service networking, health checks, and solver execution.
* **Tier 1 (Custom Solver Environment):** Challenges with standard target containers but exotic exploit dependencies provide a `solve/Dockerfile` that overrides the shared solver base image.
* **Tier 2 (Bespoke Challenge Module):** Challenges requiring custom topologies or orchestration define `archetype = "custom"` and implement their own local Dagger module registered in `dagger.toml`.



---

## 3. Repository Layout

```text
ctf-archive/
├── dagger.toml                         # Root Dagger workspace configuration
├── dagger.lock                         # Pinned engine, SDK, and base image digests
├── ci/                                 # Central orchestrator module
│   ├── dagger-module.toml
│   ├── pyproject.toml
│   └── src/
│       └── ctf_ci/
│           ├── __init__.py             # Workspace discovery, filtering, and dispatch
│           ├── archetypes.py           # Pwn, Web, and Static runner implementations
│           └── models.py               # Typed dataclasses parsed from challenge.toml
└── challenges/
    ├── pwn/
    │   └── baby-heap/                  # Tier 0: Standard pwn challenge
    │       ├── challenge.toml
    │       ├── Dockerfile
    │       ├── flag.txt
    │       ├── src/
    │       └── solve/
    │           └── solve.py
    ├── web/
    │   └── sqli-notes/                 # Tier 1: Standard web + custom solver Dockerfile
    │       ├── challenge.toml
    │       ├── Dockerfile
    │       └── solve/
    │           ├── Dockerfile
    │           └── solve.py
    ├── crypto/
    │   └── broken-lcg/                 # Tier 0: Static handout artifact challenge
    │       ├── challenge.toml
    │       ├── Dockerfile
    │       └── solve/
    │           └── solve.py
    └── pwn/
        └── custom-kernel-qemu/         # Tier 2: Bespoke local Dagger module
            ├── challenge.toml
            ├── dagger-module.toml
            └── src/
                └── custom_kernel/
                    └── __init__.py

```

---

## 4. TOML Configuration Specifications

### 4.1 Root Workspace Configuration (`dagger.toml`)

The root `dagger.toml` configures the Python SDK, sets `ci` as the primary workspace entrypoint, and registers any Tier 2 custom challenge modules.

```toml
# dagger.toml
ignore = ["**/.git", "**/__pycache__", "**/.venv"]

[modules.ci]
source = "ci"
entrypoint = true

# Tier 2 bespoke challenge modules are registered explicitly
[modules.custom-kernel-qemu]
source = "challenges/pwn/custom-kernel-qemu"

```

### 4.2 Challenge Manifest (`challenge.toml`)

Every challenge directory contains a `challenge.toml` file serving as the single source of truth for metadata, build archetype, runtime ports, and verification assertions.

#### Schema Reference

| Section / Key | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `name` | `string` | Yes | — | Unique slug matching the challenge directory name. |
| `category` | `string` | Yes | — | Top-level category (`pwn`, `web`, `rev`, `crypto`, `misc`). |
| `archetype` | `string` | Yes | — | Execution pattern: `"pwn"`, `"web"`, `"static"`, or `"custom"`. |
| `flag` | `string` | Yes | — | Expected flag string asserted in solver `stdout`. |
| `tags` | `array[str]` | No | `[]` | Searchable labels for subset execution (e.g., `["heap", "nsjail"]`). |
| `disabled` | `bool` | No | `false` | If `true`, skips the challenge during `dagger check` runs. |
| `[service]` | `table` | No | — | Network configuration for `pwn` and `web` archetypes. |
| `service.port` | `int` | No | `1337` / `8080` | Exposed container port bound to the solver network. |
| `service.protocol` | `string` | No | `"tcp"` | Transport protocol (`"tcp"` or `"http"`). |
| `service.privileged` | `bool` | No | `false` | Enables `insecure_root_capabilities` when `nsjail` requires userns clones on restricted hosts. |
| `[handout]` | `table` | No | — | Configuration for player-distributed files. |
| `handout.container_path` | `string` | No | `"/handout"` | Path inside the built container containing player artifacts. |
| `[solver]` | `table` | No | — | Overrides for exploit verification. |
| `solver.entrypoint` | `array[str]` | No | `["python3", "solve.py"]` | Command executed inside `/work/solve`. |
| `solver.timeout` | `int` | No | `60` | Maximum execution time in seconds before failing the check. |

#### Example Manifests

**Standard `pwn` Challenge (`challenges/pwn/baby-heap/challenge.toml`):**

```toml
name = "baby-heap"
category = "pwn"
archetype = "pwn"
flag = "flag{tcache_p0is0n_w1th_d4gg3r}"
tags = ["heap", "glibc-2.35", "nsjail"]

[service]
port = 1337
protocol = "tcp"

```

**Web Challenge with Custom Solver (`challenges/web/sqli-notes/challenge.toml`):**

```toml
name = "sqli-notes"
category = "web"
archetype = "web"
flag = "flag{bl1nd_sqli_aut0m4t3d}"
tags = ["sqli", "sqlite"]

[service]
port = 8080
protocol = "http"

[solver]
# Automatically builds solve/Dockerfile if present; runs custom command
entrypoint = ["python3", "solve.py", "--workers", "4"]
timeout = 120

```

**Static Artifact Challenge (`challenges/crypto/broken-lcg/challenge.toml`):**

```toml
name = "broken-lcg"
category = "crypto"
archetype = "static"
flag = "flag{trunc4t3d_lcg_latt1ce}"
tags = ["lattice", "lcg"]

[handout]
container_path = "/handout"

```

**Tier 2 Custom Challenge (`challenges/pwn/custom-kernel-qemu/challenge.toml`):**

```toml
name = "custom-kernel-qemu"
category = "pwn"
archetype = "custom"
flag = "flag{r1ng0_k3rn3l_pwn3d}"
tags = ["kernel", "qemu"]

[custom]
module = "custom-kernel-qemu"
function = "verify"

```

---

## 5. Archetype & Escape Hatch Mechanics

### Tier 0: Built-in Archetypes

1. **`pwn` Archetype:**
* Builds `challenges/<category>/<name>/Dockerfile` via BuildKit.
* Exposes `service.port` and launches the container as an ephemeral background Dagger `Service`.
* Binds the service to hostname `target` inside the solver container and executes `solve.py --host target --port <port>`.


2. **`web` Archetype:**
* Builds the challenge container and exposes `service.port` over HTTP.
* Binds the service to hostname `target` and passes `--url http://target:<port>` to the solver entrypoint.


3. **`static` Archetype:**
* Builds the challenge container without starting a network service.
* Extracts `handout.container_path` (default `/handout`) from the built image and mounts it into `/work/handout` inside the solver container before running `solve.py`.



### Tier 1: Solver Image Override (`solve/Dockerfile`)

Before falling back to the shared Python solver base image (`pwntools`, `requests`, `pycryptodome`), the orchestrator checks for `solve/Dockerfile`. If present, Dagger builds and caches that dedicated solver container—allowing individual challenges to pull heavy dependencies (e.g., SageMath, Z3, Playwright) without bloating the global solver image.

### Tier 2: Bespoke Dagger Modules (`archetype = "custom"`)

When `archetype = "custom"` is specified, the central orchestrator skips standard container-to-solver wiring and delegates verification to the challenge's dedicated Dagger module registered in `dagger.toml`. That module has full programmatic access to the Dagger SDK to orchestrate multi-service networks, custom QEMU flags, or sidecar databases while still reporting pass/fail results into the unified `dagger check` pipeline.

---

## 6. Reference Implementation (`ci` Module)

### `ci/src/ctf_ci/models.py`

```python
from dataclasses import dataclass, field
import tomllib


@dataclass(frozen=True)
class ServiceConfig:
    port: int = 1337
    protocol: str = "tcp"
    privileged: bool = False


@dataclass(frozen=True)
class SolverConfig:
    entrypoint: list[str] = field(default_factory=lambda: ["python3", "solve.py"])
    timeout: int = 60


@dataclass(frozen=True)
class HandoutConfig:
    container_path: str = "/handout"


@dataclass(frozen=True)
class CustomConfig:
    module: str = ""
    function: str = "verify"


@dataclass(frozen=True)
class ChallengeSpec:
    name: str
    category: str
    archetype: str
    flag: str
    path: str
    tags: list[str] = field(default_factory=list)
    disabled: bool = False
    service: ServiceConfig = field(default_factory=ServiceConfig)
    solver: SolverConfig = field(default_factory=SolverConfig)
    handout: HandoutConfig = field(default_factory=HandoutConfig)
    custom: CustomConfig = field(default_factory=CustomConfig)

    @classmethod
    def from_toml(cls, raw_toml: str, chall_path: str) -> "ChallengeSpec":
        data = tomllib.loads(raw_toml)
        archetype = data["archetype"]
        default_port = 8080 if archetype == "web" else 1337

        svc_raw = data.get("service", {})
        slv_raw = data.get("solver", {})
        hnd_raw = data.get("handout", {})
        cst_raw = data.get("custom", {})

        return cls(
            name=data["name"],
            category=data["category"],
            archetype=archetype,
            flag=data["flag"],
            path=chall_path,
            tags=data.get("tags", []),
            disabled=data.get("disabled", False),
            service=ServiceConfig(
                port=svc_raw.get("port", default_port),
                protocol=svc_raw.get("protocol", "http" if archetype == "web" else "tcp"),
                privileged=svc_raw.get("privileged", False),
            ),
            solver=SolverConfig(
                entrypoint=slv_raw.get("entrypoint", ["python3", "solve.py"]),
                timeout=slv_raw.get("timeout", 60),
            ),
            handout=HandoutConfig(
                container_path=hnd_raw.get("container_path", "/handout"),
            ),
            custom=CustomConfig(
                module=cst_raw.get("module", ""),
                function=cst_raw.get("function", "verify"),
            ),
        )

```

### `ci/src/ctf_ci/__init__.py`

```python
import anyio
import dagger
from dagger import check, dag, function, object_type
from .models import ChallengeSpec


@object_type
class CtfCi:
    ws: dagger.Workspace

    @classmethod
    def create(cls, ws: dagger.Workspace) -> "CtfCi":
        return cls(ws=ws)

    def _shared_solver_base(self) -> dagger.Container:
        """Cached base solver image shared across all Tier 0 challenges."""
        return (
            dag.container()
            .from_("python:3.12-slim")
            .with_exec(["apt-get", "update"])
            .with_exec(["apt-get", "install", "-y", "--no-install-recommends", "gcc", "libffi-dev"])
            .with_exec(["pip", "install", "--no-cache-dir", "pwntools", "requests", "pycryptodome"])
        )

    async def _resolve_solver(self, chall_dir: dagger.Directory) -> dagger.Container:
        """Tier 1 escape hatch: build solve/Dockerfile if present, else use shared base."""
        solve_entries = await chall_dir.entries("solve")
        if "Dockerfile" in solve_entries:
            return dag.container().build(chall_dir.directory("solve"))
        return self._shared_solver_base()

    async def _verify_standard(self, spec: ChallengeSpec, chall_dir: dagger.Directory) -> str:
        solver = await self._resolve_solver(chall_dir)
        runner = solver.with_directory("/work", chall_dir).with_workdir("/work/solve")

        if spec.archetype in ("pwn", "web"):
            service = (
                dag.container()
                .build(chall_dir)
                .with_exposed_port(spec.service.port)
                .as_service(insecure_root_capabilities=spec.service.privileged)
            )
            runner = runner.with_service_binding("target", service)

            if spec.archetype == "pwn":
                cmd = [*spec.solver.entrypoint, "--host", "target", "--port", str(spec.service.port)]
            else:
                cmd = [*spec.solver.entrypoint, "--url", f"http://target:{spec.service.port}"]

        elif spec.archetype == "static":
            handout_dir = dag.container().build(chall_dir).directory(spec.handout.container_path)
            runner = runner.with_directory("/work/handout", handout_dir)
            cmd = list(spec.solver.entrypoint)

        else:
            raise ValueError(f"Unsupported standard archetype: {spec.archetype}")

        return await runner.with_exec(cmd).stdout()

    async def _discover(
        self,
        category: str = "",
        name: str = "",
        tag: str = "",
        changed_files: list[str] | None = None,
    ) -> list[ChallengeSpec]:
        toml_paths = await self.ws.glob("challenges/*/*/challenge.toml")
        selected: list[ChallengeSpec] = []

        for toml_path in sorted(toml_paths):
            raw = await self.ws.file(toml_path).contents()
            chall_path = toml_path.removesuffix("/challenge.toml")
            spec = ChallengeSpec.from_toml(raw, chall_path)

            if spec.disabled:
                continue
            if category and spec.category != category:
                continue
            if name and spec.name != name:
                continue
            if tag and tag not in spec.tags:
                continue
            if changed_files is not None and not any(
                f.startswith(chall_path) or f.startswith("ci/") for f in changed_files
            ):
                continue

            selected.append(spec)

        return selected

    @check
    async def verify_all(self) -> str:
        """Default check invoked by `dagger check` across all standard challenges."""
        return await self.test()

    @function
    async def test(
        self,
        category: str = "",
        name: str = "",
        tag: str = "",
        changed_files: list[str] | None = None,
    ) -> str:
        """Build and verify a filtered subset of CTF challenges concurrently."""
        specs = await self._discover(
            category=category,
            name=name,
            tag=tag,
            changed_files=changed_files,
        )
        if not specs:
            return "No matching challenges found."

        results: list[str] = []

        async def run_one(spec: ChallengeSpec):
            # Tier 2 custom challenges are executed via their own workspace module checks
            if spec.archetype == "custom":
                results.append(f"[DELEGATED] {spec.category}/{spec.name} -> module:{spec.custom.module}")
                return

            chall_dir = self.ws.directory(spec.path)
            output = await self._verify_standard(spec, chall_dir)

            if spec.flag not in output:
                raise AssertionError(
                    f"[{spec.category}/{spec.name}] Exploit finished but expected flag was not found."
                )
            results.append(f"[PASS] {spec.category}/{spec.name}")

        async with anyio.create_task_group() as tg:
            for spec in specs:
                tg.start_soon(run_one, spec)

        return "\n".join(sorted(results))

    @function
    async def export_handouts(self, category: str = "", name: str = "") -> dagger.Directory:
        """Collect player handout directories across challenges into a single exportable tree."""
        specs = await self._discover(category=category, name=name)
        bundle = dag.directory()

        for spec in specs:
            if spec.archetype in ("static", "pwn"):
                chall_dir = self.ws.directory(spec.path)
                built = dag.container().build(chall_dir)
                entries = await built.entries("/")
                if spec.handout.container_path.lstrip("/") in entries:
                    handout = built.directory(spec.handout.container_path)
                    bundle = bundle.with_directory(f"{spec.category}/{spec.name}", handout)

        return bundle

```

---

## 7. Operational Workflows & CI Integration

### Local Developer CLI Commands

```bash
# Run all workspace checks (both standard archetypes and Tier 2 custom modules)
dagger check

# Run all challenges in a specific category
dagger call test --category=pwn

# Run a single challenge during authoring
dagger call test --category=pwn --name=baby-heap

# Filter by metadata tag in challenge.toml
dagger call test --tag=nsjail

# Export all player handout artifacts to ./dist/handouts/
dagger call export-handouts export --path=./dist/handouts

```

### Pull Request Diff-Scoped CI (GitHub Actions)

In pull requests, CI computes the changed file list and passes it to `--changed-files`. If a PR modifies only `challenges/web/sqli-notes/`, only that challenge builds and runs its solver; if `ci/` is modified, the entire archive is verified.

```yaml
name: Verify CTF Challenges
on:
  pull_request:
  push:
    branches: [main]

jobs:
  verify:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Compute changed paths
        id: diff
        run: |
          if [ "${{ github.event_name }}" = "pull_request" ]; then
            FILES=$(git diff --name-only origin/${{ github.base_ref }}...HEAD | paste -sd, -)
          else
            FILES=""
          fi
          echo "files=$FILES" >> "$GITHUB_OUTPUT"

      - name: Run Dagger verification
        uses: dagger/dagger-for-github@v7
        with:
          version: "latest"
          verb: call
          args: >
            test
            ${{ steps.diff.outputs.files != '' && format('--changed-files={0}', steps.diff.outputs.files) || '' }}

```

---

## 8. Security & Runtime Considerations

* **Unprivileged User Namespaces (`nsjail`):** Standard `pwn` challenges using `pwn.red/jail` or `nsjail` create Linux user, PID, and mount namespaces. Ensure CI runners allow unprivileged user namespaces (`kernel.unprivileged_userns_clone=1`) or set `privileged = true` under `[service]` in `challenge.toml` for specific jailed challenges.
* **Flag Isolation:** Challenge `flag.txt` files live inside the repository for automated CI verification, while player handouts are built into an explicit `/handout` stage inside the challenge `Dockerfile`. Exporting player bundles via `export-handouts` guarantees unredacted flags or source solutions are never accidentally packaged into player downloads.
* **Deterministic Base Images:** Running `dagger workspace update` locks external base images and SDK versions in `dagger.lock`, preventing upstream Ubuntu or Python image updates from silently breaking historical challenges years after an event concludes.

---

## 9. Implementation Notes (Phase 0 spike, 2026-11-15)

Verified against Dagger CLI **v1.0.0-beta.27** with Python SDK module `dagger.io/sdk/python` **v1.8.0**, engine on rootless podman 4.9 (WSL2). These notes supersede the reference code above where they conflict.

**Workspace & module setup**
* `dagger init` creates `dagger.toml`; SDKs are themselves modules: `dagger module install dagger.io/sdk/python`, then `dagger -y module init python --name=ci --path=ci --main`.
* `dagger.lock` is real (pins SDK git refs/images); refresh with `dagger lock update`. There is no `dagger workspace update`.
* The module manifest is `dagger-module.toml`. The SDK vendors `ci/sdk/` and generated clients `ci/clients/` and emits type definitions to `ci/sdk/entrypoint/types.dang`. **After changing any function signature, run `dagger -y generate`** — otherwise the engine keeps serving the old types. The `python-sdk:stale` check catches forgotten regeneration.
* Python requires 3.14 inside the module runtime. Core types are imported from `dagger_clients.core` (`Container`, `Directory`, `Workspace`, `core()` replaces `dag`); decorators (`object_type`, `function`, `field`, `check`, `collection`, `get`, `keys`) from `dagger`.

**API corrections to §6**
* `dag.container().build(dir)` no longer exists → `dir.docker_build(dockerfile=, build_args=[BuildArg], target=, secrets=)`. There is **no named-build-context** support, so a Dockerfile cannot `FROM` an image built in the same session.
* A module object **cannot store a `Workspace` field** (engine error). Take `ws: Workspace` in `create()` and store `ws.directory("/", exclude=[...])`. Do not pass `gitignore=True`: nested challenge `.gitignore` files would drop real challenge files.
* Discovery works with `await Directory.glob("events/*/*/*/challenge.toml")` (also `Workspace.glob`).
* `Container.as_service(use_entrypoint=True, insecure_root_capabilities=True)` runs nsjail-based challenges fine on the local rootless engine.
* `with_service_binding("target", svc)` + `with_exposed_port` work as designed.

**Checks & selection (replaces the hand-rolled `test --category/--name/--tag` filters)**
* `@function` + `@check` on methods returning `None`; raising fails the check.
* A `@collection` object type with a `keys()` field and a `@get` function exposes **one check per item**. With `Challenges` keyed by challenge path and `Challenge.build`/`Challenge.verify` checks, `dagger check -l --all` lists `ci  events/.../verifier  build|verify`, and the CLI auto-generates filters: `dagger check --ci-challenge=events/2020/midnight-sun-quals/verifier`, `--check=verify`, `--ci-challenges`, plus DAG links with wildcards (`dagger help links`).
* `dagger check` runs checks from every workspace module (e.g. `python-sdk:stale`), so Tier 2 modules just expose their own checks; no runtime dispatch is needed.
* `dagger call` is now `dagger api call`; `dagger api functions` lists functions.
* Failure details (exception text, solver output) only show with `dagger -vvv --progress=plain check ...`; default output shows just the failing check and exit code.

**Smoke test results**
* `events/2020/midnight-sun-quals/verifier`: built from `docker/`, served on 1337, unmodified `exploit/exploit.py localhost` reached it via an in-solver `socat` forward `localhost:31337 → target:1337`, flag asserted. First run ~2.5 min, cached rerun <1 s.
* `events/2026/sakerhets-sm-2026-final/cryptoflex`: privileged nsjail service started and served its menu through `nsjail`.

**Learned during implementation**
* Selection: repeating one dimension flag ORs values (`--ci-build=a --ci-build=b`); different dimensions AND; several positional links with different filters are rejected ("require a union of workspace views"). `scripts/ci.sh` therefore runs one `dagger check` per collection.
* Collection items are callable as `dagger api call builds get --key=<path> <function>` (e.g. the `exec` debug helper, or `verifications get --key=<path> solve --solver=<name>`).
* Module exceptions surface only at `-vvv --progress=plain`; the module condenses engine errors (`_readable`) to the failing command and its stderr tail. Service (target) logs are not shown at all — reproduce with the `exec` helper instead.
* Docker Hub `livectf/livectf:finals-*` were last pushed 2023-08 (Ubuntu 22.04); `quals-*` 2025-04. 2025 finals challenges therefore build `FROM livectf/livectf:quals-nsjail`.
* The LiveCTF submitter reads `.config.toml` from its cwd; in qualifiers mode it just prints `Flag: <flag>`, so CI writes a qualifiers config (`flag_options.livectf`) instead of stubbing the binary.
* kCTF healthchecks need `/kctf/pow/pow.conf` (`service.files`), otherwise `kctf_pow` prints no PoW banner and the healthcheck blocks.
* Every solver gets the player handout (the `export_handouts` view of the challenge) at `/handout`, with archives unpacked in place, replacing §5's `/work/handout`. `solvers.handout_path` additionally mounts it where an unedited solver expects it (e.g. LiveCTF solvers reading `../../../handouts/<name>/handout/challenge`).
* Solvers never get the challenge directory, which holds `challenge.toml` (the flag) and non-handout source: only `solvers.dir` at `/work/<dir>`, or for a root-level solver (`dir = "."`) only its `solvers.files`. The parser rejects a `dir`/`files` outside the challenge and a solver `image` whose build context would be the challenge root.
* Python servers that spawn a shell (LiveCTF finals) can read ahead and swallow a solver's piped `./submitter` line before the shell starts; `solvers.stdin_delay` waits before feeding stdin.
