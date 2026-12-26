# Maintaining this archive

Notes for importing and indexing challenges. If you just want to browse the
collection, see the [challenge index](../README.md#index) in the root README.

## Adding challenges

See `templates/CHALLENGE_README.md.template` for the per-challenge cover-page
format. Helper scripts:

- `scripts/find_author_challenges.py <path-to-cloned-source-repo>` — scans a
  cloned repo for author metadata / git-blame signals to find candidate
  challenges.
- `scripts/generate_index.py` — rebuilds the sources table below and the
  challenge index in the root `README.md`, from `docs/sources.yaml` and each
  challenge's front-matter. Run after adding a source repo URL or importing
  challenges.

## Sources

Tracked in `docs/sources.yaml` (event name, source repo URL, subdirectory `path`
when several events share one repo, and import status). Update that file —
filling in a `repo` URL, a `path` for shared repos, or flipping `status` to
`in-progress`/`done` — then rerun `scripts/generate_index.py` to refresh
this table.

<!-- BEGIN SOURCES -->
| Event | Repo | Path | Status |
|---|---|---|---|
| Midnight Sun 2018 Quals | [git@github.com:ZetaTwo/midnightsunctf-2018.git](git@github.com:ZetaTwo/midnightsunctf-2018.git) | challenges | done |
| Midnight Sun 2018 Finals | [git@github.com:ZetaTwo/midnightsunctf-2018.git](git@github.com:ZetaTwo/midnightsunctf-2018.git) | finals/challenges | done |
| Midnight Sun 2019 Quals | [git@github.com:ZetaTwo/midnightsunctf-2019.git](git@github.com:ZetaTwo/midnightsunctf-2019.git) | qualifiers/zetatwo | done |
| Midnight Sun 2019 Finals | [git@github.com:ZetaTwo/midnightsunctf-2019.git](git@github.com:ZetaTwo/midnightsunctf-2019.git) | finals/zetatwo | done |
| Midnight Sun 2020 Quals | [git@github.com:ZetaTwo/midnightsunctf-2020.git](git@github.com:ZetaTwo/midnightsunctf-2020.git) | qualifiers/zetatwo | done |
| Midnight Sun 2020 Finals | [git@github.com:ZetaTwo/midnightsunctf-2020.git](git@github.com:ZetaTwo/midnightsunctf-2020.git) | finals/zetatwo | done |
| Midnight Sun 2021 Quals | [git@github.com:ZetaTwo/midnightsunctf-2021.git](git@github.com:ZetaTwo/midnightsunctf-2021.git) |  | done |
| Midnight Sun 2021 Finals | [git@github.com:ZetaTwo/midnightsunctf-2021.git](git@github.com:ZetaTwo/midnightsunctf-2021.git) | finals/zetatwo | done |
| Google CTF 2021 | [https://github.com/google/google-ctf](https://github.com/google/google-ctf) | 2021/quals/hw-comlink | done |
| Google CTF 2022 | [https://github.com/google/google-ctf](https://github.com/google/google-ctf) | 2022/quals | done |
| Google CTF 2023 | [https://github.com/google/google-ctf](https://github.com/google/google-ctf) | 2023/quals/misc-mine-the-gap | done |
| Google CTF 2024 | [https://github.com/google/google-ctf](https://github.com/google/google-ctf) | 2024/quals/rev-notobfuscated | done |
| LiveCTF 2022 Finals | [https://github.com/Live-CTF/LiveCTF-DEFCON30](https://github.com/Live-CTF/LiveCTF-DEFCON30) | challenges | done |
| LiveCTF 2023 Quals | [https://github.com/Live-CTF/LiveCTF-DEFCON31](https://github.com/Live-CTF/LiveCTF-DEFCON31) | qualifiers/challenges | done |
| LiveCTF 2023 Finals | [https://github.com/Live-CTF/LiveCTF-DEFCON31](https://github.com/Live-CTF/LiveCTF-DEFCON31) | finals/challenges | done |
| LiveCTF 2024 Quals | [https://github.com/Live-CTF/LiveCTF-DEFCON32](https://github.com/Live-CTF/LiveCTF-DEFCON32) | qualifiers/challenges | done |
| LiveCTF 2024 Finals | [https://github.com/Live-CTF/LiveCTF-DEFCON32](https://github.com/Live-CTF/LiveCTF-DEFCON32) | finals/challenges | done |
| LiveCTF 2025 Quals | [https://github.com/Live-CTF/LiveCTF-DEFCON33](https://github.com/Live-CTF/LiveCTF-DEFCON33) | qualifiers/challenges | done |
| LiveCTF 2025 Finals | [https://github.com/Live-CTF/LiveCTF-DEFCON33](https://github.com/Live-CTF/LiveCTF-DEFCON33) | finals/challenges | done |
| LiveCTF 2026 Quals | [https://github.com/Live-CTF/LiveCTF-DEFCON34](https://github.com/Live-CTF/LiveCTF-DEFCON34) |  | done |
| Säkerhets-SM 2016 | [git@github.com:Kodsport/sakerhetssm-2016.git](git@github.com:Kodsport/sakerhetssm-2016.git) | problems | done |
| Säkerhets-SM 2019 | [git@github.com:Kodsport/sakerhetssm-2019.git](git@github.com:Kodsport/sakerhetssm-2019.git) |  | done |
| Säkerhets-SM 2020 | [git@github.com:Kodsport/sakerhetssm-2020.git](git@github.com:Kodsport/sakerhetssm-2020.git) |  | done |
| Säkerhets-SM 2021 Kval | [git@github.com:Kodsport/sakerhetssm-2021.git](git@github.com:Kodsport/sakerhetssm-2021.git) | kval | done |
| Säkerhets-SM 2021 Final | [git@github.com:Kodsport/sakerhetssm-2021.git](git@github.com:Kodsport/sakerhetssm-2021.git) | final | done |
| Säkerhets-SM 2022 Kval | [git@github.com:Kodsport/sakerhetssm-2022.git](git@github.com:Kodsport/sakerhetssm-2022.git) | kval | done |
| Säkerhets-SM 2022 Final | [git@github.com:Kodsport/sakerhetssm-2022.git](git@github.com:Kodsport/sakerhetssm-2022.git) | final | done |
| Säkerhets-SM 2023 Kval | [git@github.com:Kodsport/sakerhetssm-2023.git](git@github.com:Kodsport/sakerhetssm-2023.git) | kval | done |
| Säkerhets-SM 2023 Final | [git@github.com:Kodsport/sakerhetssm-2023.git](git@github.com:Kodsport/sakerhetssm-2023.git) | final | done |
| Säkerhets-SM 2024 Kval | [git@github.com:Kodsport/sakerhetssm-problemskapning.git](git@github.com:Kodsport/sakerhetssm-problemskapning.git) | 2024-kval | done |
| Säkerhets-SM 2024 Final | [git@github.com:Kodsport/sakerhetssm-problemskapning.git](git@github.com:Kodsport/sakerhetssm-problemskapning.git) | 2024-final | done |
| Säkerhets-SM 2025 Kval | [git@github.com:Kodsport/sakerhetssm-problemskapning.git](git@github.com:Kodsport/sakerhetssm-problemskapning.git) | 2025-kval | done |
| Säkerhets-SM 2025 Final | [git@github.com:Kodsport/sakerhetssm-problemskapning.git](git@github.com:Kodsport/sakerhetssm-problemskapning.git) | 2025-final | done |
| Säkerhets-SM 2026 Kval | [git@github.com:Kodsport/sakerhetssm-problemskapning.git](git@github.com:Kodsport/sakerhetssm-problemskapning.git) | 2026-kval | done |
| Säkerhets-SM 2026 Final | [git@github.com:Kodsport/sakerhetssm-problemskapning.git](git@github.com:Kodsport/sakerhetssm-problemskapning.git) | 2026-final | done |
| SCSC 2025 Kval | [git@github.com:Kodsport/sakerhetssm-wargame-problem.git](git@github.com:Kodsport/sakerhetssm-wargame-problem.git) | SCSC/2025-kval | done |
| SCSC 2025 Final | [git@github.com:Kodsport/sakerhetssm-wargame-problem.git](git@github.com:Kodsport/sakerhetssm-wargame-problem.git) | SCSC/2025-final | done |
| SCSC 2026 Kval | [git@github.com:Kodsport/sakerhetssm-wargame-problem.git](git@github.com:Kodsport/sakerhetssm-wargame-problem.git) | SCSC/2026-kval | done |
| SCSC 2026 Final | [git@github.com:Kodsport/sakerhetssm-wargame-problem.git](git@github.com:Kodsport/sakerhetssm-wargame-problem.git) | SCSC/2026-final | done |
| Knäck Koden Kval | [git@github.com:Kodsport/sakerhetssm-wargame-problem.git](git@github.com:Kodsport/sakerhetssm-wargame-problem.git) | knackkoden | done |
| Knäck Koden Final | [git@github.com:Kodsport/sakerhetssm-wargame-problem.git](git@github.com:Kodsport/sakerhetssm-wargame-problem.git) | knackkoden-final | done |
<!-- END SOURCES -->
