# CTF Challenges by ZetaTwo

An archive of CTF challenges authored by Calle Svensson (`zetatwo`), collected
from the various CTF-organizer repositories they were originally written in.
Each challenge keeps its original source, handout, and solution files
alongside a cover-page `README.md` with context about the challenge.

## Layout

```
events/<year>-<event-slug>/<challenge-slug>/
  README.md          # cover page: metadata front-matter + description/context
  ...                # original challenge files (source, Dockerfile, handout, solution, etc)
```

## Adding challenges

See `templates/CHALLENGE_README.md.template` for the per-challenge cover-page
format. Helper scripts:

- `scripts/find_author_challenges.py <path-to-cloned-source-repo>` — scans a
  cloned repo for author metadata / git-blame signals to find candidate
  challenges.
- `scripts/generate_index.py` — rebuilds both tables below (sources and
  challenge index) from `sources.yaml` and each challenge's front-matter.
  Run after adding a source repo URL or importing challenges.

## Sources

Tracked in `sources.yaml` (event name, source repo URL, import status).
Update that file — filling in a `repo` URL or flipping `status` to
`in-progress`/`done` — then rerun `scripts/generate_index.py` to refresh
this table.

<!-- BEGIN SOURCES -->
| Event | Repo | Status |
|---|---|---|
| Midnight Sun 2019 Quals | _unknown_ | not-started |
| Midnight Sun 2019 Finals | _unknown_ | not-started |
| Midnight Sun 2020 Quals | _unknown_ | not-started |
| Midnight Sun 2020 Finals | _unknown_ | not-started |
| Midnight Sun 2021 Quals | _unknown_ | not-started |
| Midnight Sun 2021 Finals | _unknown_ | not-started |
| Google CTF 2021 | _unknown_ | not-started |
| Google CTF 2022 | _unknown_ | not-started |
| Google CTF 2023 | _unknown_ | not-started |
| Google CTF 2024 | _unknown_ | not-started |
| LiveCTF 2022 Finals | _unknown_ | not-started |
| LiveCTF 2023 Quals | _unknown_ | not-started |
| LiveCTF 2023 Finals | _unknown_ | not-started |
| LiveCTF 2024 Quals | _unknown_ | not-started |
| LiveCTF 2024 Finals | _unknown_ | not-started |
| LiveCTF 2025 Quals | _unknown_ | not-started |
| LiveCTF 2025 Finals | _unknown_ | not-started |
| LiveCTF 2026 Quals | _unknown_ | not-started |
| Säkerhets-SM 2016-2026 | _unknown_ | not-started |
| SNHT ??? | _unknown_ | not-started |
<!-- END SOURCES -->

## Index

<!-- BEGIN CHALLENGE INDEX -->
_No challenges archived yet._
<!-- END CHALLENGE INDEX -->
