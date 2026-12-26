# agent.md — CTF Challenges Archive

Notes for whichever agent picks up work on this repo next. See `README.md`
for the user-facing description; this file is the working-context/status
doc.

## What this repo is

A personal archive of CTF challenges **authored by Calle Svensson**
(`zetatwo` / `Zeta Two`, git identity `Calle Svensson
<calle.svensson@zeta-two.com>`), pulled out of various CTF-organizer repos
where they originally lived mixed in with challenges by other authors. The
goal is one place with every challenge's source, handout, and solution
files, plus a short cover page per challenge. Currently a private, local-only
repo — not pushed anywhere, no decision yet on whether/when it goes public.

## Layout

```
events/<year>/<event-slug>/<challenge-slug>/
  README.md              # cover page: YAML front-matter + description/context
  ORIGINAL_README.md     # only if the source challenge shipped its own README (preserved, not overwritten)
  ...                    # original challenge files as-is (source, Dockerfile, handout, solution, flag, etc)
```

`<event-slug>` gets a `-quals` / `-finals` suffix when an event has separate
stages (e.g. `events/2018/midnight-sun-quals/`,
`events/2018/midnight-sun-finals/`) — no extra nesting level for the stage,
it's baked into the slug. Single-stage events just don't have the suffix.

Root files:
- `README.md` — project overview + two auto-generated tables (Sources,
  Challenge Index) between `<!-- BEGIN/END ... -->` markers.
- `docs/sources.yaml` — one entry per event: `event`, `repo`, `path` (subdir
  within the repo when several events share one repo), `status`
  (`not-started` / `in-progress` / `done`), optional free-text `note`.
- `templates/CHALLENGE_README.md.template` — the per-challenge cover-page
  format.
- `scripts/find_author_challenges.py <cloned-repo-path>` — greps for author
  metadata (`Calle Svensson`, the email, `zeta[ -]?two` regex) and falls
  back to a git-blame-by-directory summary. **Surfaces candidates only —
  never trust it blindly, see gotchas below.**
- `scripts/generate_index.py` — rebuilds both README tables from
  `docs/sources.yaml` and every challenge's front-matter. Run after any import;
  `--check` (run by `scripts/ci.sh` and CI) fails if README.md is stale.

## Current state (as of the 2021 import)

19 challenges archived, all from Midnight Sun so far:

| Event | Challenges |
|---|---|
| 2018 Quals | blindpwn, diary, whistleblower |
| 2018 Finals | blinderpwn, creature, wifi-dga |
| 2019 Quals | dr-evil, polyshell |
| 2019 Finals | essay, essay2 |
| 2020 Quals | masterpiece, midimaker, python-obfuscation, starcraft, verifier, verifier2 |
| 2020 Finals | oceans-shell, pwn-maze |
| 2021 Quals | *(none — confirmed empty, see below)* |
| 2021 Finals | secret-diary |

All Midnight Sun sources in `docs/sources.yaml` are `status: done`. One commit
per source repo (see `git log`).

**Not started yet** (`status: not-started` in `docs/sources.yaml`): Google CTF
2021–2024 (one shared repo, `google/google-ctf`), LiveCTF Finals/Quals
2022–2026 (one repo per year), Säkerhets-SM 2016–2026 (several years share
`Kodsport/sakerhetssm-problemskapning`), and `SNHT ???` (repo URL still
unknown — ask the user).

## Workflow for the next source repo

1. Clone with **SSH** (`git@github.com:...`) for the `ZetaTwo/*` repos —
   HTTPS fails non-interactively since they're private/need auth. Other
   orgs (google, Kodsport, Live-CTF) may be public HTTPS.
2. Run `scripts/find_author_challenges.py` on the clone, but don't stop
   there — see gotchas.
3. Cross-check every candidate against the **per-challenge or per-event
   `chall.json`/`challs.json` `author` field**. This is the ground truth,
   above metadata-grep and *far* above git blame or directory naming.
4. Anything with no metadata and not listed in the event's official
   challenge list = ambiguous. Default policy so far (confirmed with the
   user once, applied consistently since): **exclude ambiguous/unpublished
   challenges**, note what was excluded and why in the commit message. Ask
   the user if a new case doesn't clearly fit the existing pattern.
5. Copy confirmed challenge dirs verbatim into
   `events/<year>/<event-slug[-quals|-finals]>/<slug>/`. Flags are kept
   as-is (user decision — private archive for now).
6. **Check for a pre-existing `README.md`** in the copied challenge dir
   before writing the cover page — if one exists (original author's dev
   notes), `mv` it to `ORIGINAL_README.md` first, don't clobber it. (The
   `Write` tool will refuse and error if you try to overwrite without
   reading first — that's your tripwire.)
7. Write the cover-page `README.md` per the template.
   Then generate the CI manifest: `scripts/bootstrap_challenge_toml.py --write <dir>`,
   review it, and wire up solvers where feasible (see "Build & CI" below).
8. Update `docs/sources.yaml` (`path`, `status: done`), run
   `scripts/generate_index.py`.
9. **Before `git add`**: grep the new files for secrets/PII (private keys,
   participant DBs/emails — organizer-only cruft that sometimes sits next
   to challenge dirs in these repos, e.g. 2018 had
   `infrastructure/*.pem` and `scoreboard_emails.*` at the repo root).
10. **After `git add`**, diff the full copied-file list against what
    actually got staged: `comm -23 <(find events/<dir> -type f | sort)
    <(git diff --cached --name-only -- events/<dir> | sort)`. Anything left
    over got silently skipped by a nested `.gitignore` in the source repo
    (real gotcha, see below) — `git add -f` it if it's genuinely part of
    the challenge.
11. Commit — one commit per source repo, message lists only what was
    imported (not what was skipped/excluded; that detail lives in the
    commit body if worth keeping, not the summary).

## Build & CI (Dagger)

Design and verified API notes: `DESIGN-DAGGER.md` (§9 supersedes the
reference code). Dagger CLI v1.0.0-beta.27, module in `ci/` (Python SDK).

- Each challenge has a `challenge.toml` (CI settings only; title/event/
  category come from the README front-matter). `status`:
  `verify` (build + run solvers + assert flag), `build`, `manual`,
  `unsupported` (always give a `reason`). Schema: `ci/src/ci/models.py`.
- Multi-container deploys: the primary `[service]` plus any `[[services]]`
  sidecars all get a session-wide `with_hostname` (the sidecar's `name`, or
  `[service].name`, default "target"), so services reach each other by name —
  including a sidecar calling back to the primary. Do NOT try to bind the
  primary into a sidecar: Dagger's content-addressed graph forbids the cycle.
  The solver reaches the primary as `target` and each sidecar by its `name`.
  Dagger health-checks every port the image EXPOSEs, so a stale `EXPOSE` that
  doesn't match the serving port fails startup — fix the Dockerfile. Inter-
  service traffic comes from Dagger's own 10.x network, not Docker's 172.x, so
  an app IP allow-list may need a deploy-only widening (prefer an env knob that
  defaults to the shipped list, like great-offers' `SMS_EXTRA_ALLOWED_IPS`).
- `dagger check` runs everything; `dagger check -l --all` lists per-challenge
  checks; `dagger check --ci-build=<path>` / `--ci-verification=<path>`
  select one; `scripts/ci.sh` runs only what changed vs `main`.
  Failure details only show with `dagger -vvv --progress=plain check ...`.
- `dagger api call report` prints a status table;
  `dagger api call verifications challenge --path=<p> solve --solver=<name>`
  runs one solver.
- After changing any function signature in `ci/src/ci/`, run
  `dagger -y generate` (regenerates `ci/sdk/entrypoint/types.dang`).
- Edit policy: never change the challenge concept. Build/deploy files
  (Dockerfiles, base images, compose, jail configs) may be modernised in
  place. Solvers may get host/port→argv edits in place; anything bigger goes
  in a separate `solve-ci.py`. Solvers should not hardcode libc offsets.
- LiveCTF: `flag_options.livectf = true` overwrites `.config.toml` with a
  qualifiers-mode config, so the image's real `./submitter` prints the CI
  test flag. Solvers ending in `interactive()` get `stdin = "./submitter\n"`
  (add `stdin_delay` when a Python server would swallow it before the shell
  starts).
- Solvers never see the challenge directory (it holds the flag and
  non-handout source). A solver in a subdir gets that dir at `/work/<dir>`; a
  solver at the challenge root (`dir = "."`) gets only its `files` (e.g.
  `files = ["solve-ci.py"]`) at `/work`. Anything else must come from the
  handout: `handout_path = "."` puts it next to a root solver (for
  `./binary` checks), `".."` at the challenge root for a subdir solver
  reading `../src/...`. If the handout is generated (e.g. dr-evil's pcap),
  build it in a Dockerfile and use `handout.container_files`.
- Build outputs (binaries, handout archives, generated scripts/images) are
  not committed: the Dockerfile builds them and `handout.container_files`
  exposes them (a service image keeps its handout under e.g. `/dist`, or
  `/chroot/...` for nsjail images). Before deleting a committed output,
  check the source really rebuilds it (rev-durins-dorrar's source does
  not match its shipped binary) and that the solver does not hardcode
  per-build values (eclipse's path and jeans' script order come from
  unseeded randomness, so those stay committed). Pin toolchains and
  upstream clones to what built the original (rustc nightly date from the
  binary's strings, Zig from its LLD version, GitHub commits before the
  event). A `manual`/`unsupported` challenge whose handout is buildable
  gets `status = "build"` so CI builds it.
- Solvers always get the player handout at `/handout` (handout.files plus
  image files, archives unpacked in place, e.g. LiveCTF
  `/handout/handout/challenge`); `handout_path` also places it where an
  unedited solver expects it. Read offsets/symbols from it, not constants.
- Running a handout binary straight off the `/handout` mount can give
  intermittent wrong results under Dagger (seen on 2025 SCSC `jeans`: same
  bytes, passed every time under plain `docker run`, flaky under Dagger).
  Copy it to a local path (`shutil.copy` + `chmod +x`) and run that.
- A `build` status only proves the image builds: when moving a challenge to
  a newer runtime (e.g. Python 2 → 3), verify it actually serves.

## Gotchas learned the hard way (read before repeating work)

- **Git blame lies.** In the 2018 repo the whole thing was pushed as one
  squashed commit, so blame showed Calle as "author" of literally
  everyone's challenges. In 2019/2020, blame showed Calle as top committer
  on several directories (`finals/sapo`, `finals/klondike`,
  `qualifiers/zetatwo_fulhack`, etc.) that turned out to belong to *other*
  people per the official `chall.json`/`challs.json` — he'd just committed
  infra/ansible/generator work into their folders. **Always confirm via
  per-challenge author metadata, never blame alone.**
- **Author-named directories can mislead too.** `zetatwo_fulhack/` in the
  2020 repo sounded like Calle's, but its own `chall.json` says
  `"author": "b0bb"` — Calle only wrote the challenge generator script that
  lives there.
- **Nested `.gitignore` silently drops real files.** The 2019 `essay/`
  challenge shipped its own `.gitignore` listing `essay` (the compiled
  binary) — a plain `git add` on the parent dir skipped it even though it
  was copied to disk. Only caught by diffing `find` output against staged
  files (step 10 above). Do this every time, not just when something looks
  off.
- **Some challenges ship their own `README.md`.** Don't let the cover-page
  write silently clobber the original author's build/dev notes — preserve
  as `ORIGINAL_README.md` (done for 2020 `python-obfuscation` and
  `oceans-shell`).
- **Organizer repos carry non-challenge cruft**: private keys, participant
  DBs, scoreboard exports with emails. These live at the repo root or in
  `infrastructure`/`db`/`ansible`-style dirs, not inside challenge folders,
  so the normal per-challenge copy step naturally avoids them — but
  worth an explicit grep pass before committing regardless.
- **`diff` may be shadowed by a shell function** in this environment
  (zsh snapshot weirdness) — use `command diff` if a plain `diff -r` errors
  with "function definition file not found".
