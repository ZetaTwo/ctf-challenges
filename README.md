# CTF Challenges by ZetaTwo

An archive of CTF challenges authored by Calle Svensson (`zetatwo`), collected
from the various CTF-organizer repositories they were originally written in.
Each challenge keeps its original source, handout, and solution files
alongside a cover-page `README.md` with context about the challenge.

> [!WARNING]
> This repository is still being organized and cleaned up.
> Structure, metadata, and contents may change as more challenges are
> imported and tidied.

## Layout

```
events/<year>/<event-slug>/<challenge-slug>/
  README.md          # cover page: metadata front-matter + description/context
  ...                # original challenge files (source, Dockerfile, handout, solution, etc)
```

`<event-slug>` gets a `-quals` / `-finals` suffix when an event is split into
separate stages (e.g. `events/2018/midnight-sun-quals/`,
`events/2018/midnight-sun-finals/`).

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

Tracked in `sources.yaml` (event name, source repo URL, subdirectory `path`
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

## Index

<!-- BEGIN CHALLENGE INDEX -->
| Year | Event | Challenge | Category | Difficulty | CI |
|---|---|---|---|---|---|
| 2016 | Säkerhets-SM 2016 | [Huvud, axlar, knä & tå](events/2016/sakerhets-sm-2016/zip/README.md) | forensics | easy | verify |
| 2016 | Säkerhets-SM 2016 | [Mupparna](events/2016/sakerhets-sm-2016/cookie/README.md) | web | easy | manual |
| 2016 | Säkerhets-SM 2016 | [Rock till Roll](events/2016/sakerhets-sm-2016/substitution/README.md) | crypto | easy | unsupported |
| 2016 | Säkerhets-SM 2016 | [SSH för dummies](events/2016/sakerhets-sm-2016/ssh/README.md) | misc | easy | manual |
| 2016 | Säkerhets-SM 2016 | [Spion mot Spion](events/2016/sakerhets-sm-2016/useragent/README.md) | web | easy | manual |
| 2016 | Säkerhets-SM 2016 | [Superhemliga klubben](events/2016/sakerhets-sm-2016/sqli/README.md) | web | easy | manual |
| 2016 | Säkerhets-SM 2016 | [Unix för dummies](events/2016/sakerhets-sm-2016/grep/README.md) | misc | easy | manual |
| 2018 | Midnight Sun 2018 Finals | [Blinder Pwn](events/2018/midnight-sun-finals/blinderpwn/README.md) | pwn | hard | verify |
| 2018 | Midnight Sun 2018 Finals | [Crawling Code Creature](events/2018/midnight-sun-finals/creature/README.md) | rev | hard | verify |
| 2018 | Midnight Sun 2018 Finals | [Encrypted ESPionage Equipment](events/2018/midnight-sun-finals/wifi-dga/README.md) | rev | hard | unsupported |
| 2018 | Midnight Sun 2018 Quals | [blindpwn](events/2018/midnight-sun-quals/blindpwn/README.md) | pwn | easy | verify |
| 2018 | Midnight Sun 2018 Quals | [diary](events/2018/midnight-sun-quals/diary/README.md) | forensics | easy | verify |
| 2018 | Midnight Sun 2018 Quals | [whistleblower](events/2018/midnight-sun-quals/whistleblower/README.md) | crypto | medium | verify |
| 2019 | Midnight Sun 2019 Finals | [Essay](events/2019/midnight-sun-finals/essay/README.md) | pwn | unknown | build |
| 2019 | Midnight Sun 2019 Finals | [Essay V2](events/2019/midnight-sun-finals/essay2/README.md) | pwn | unknown | build |
| 2019 | Midnight Sun 2019 Quals | [Dr. Evil](events/2019/midnight-sun-quals/dr-evil/README.md) | forensics | unknown | verify |
| 2019 | Midnight Sun 2019 Quals | [polyshell](events/2019/midnight-sun-quals/polyshell/README.md) | misc | unknown | verify |
| 2019 | Säkerhets-SM 2019 | [Bish Bash Bosh](events/2019/sakerhets-sm-2019/bish-bash-bosh/README.md) | rev | unknown | verify |
| 2019 | Säkerhets-SM 2019 | [Code Cemetery](events/2019/sakerhets-sm-2019/cemetery/README.md) | rev | unknown | verify |
| 2019 | Säkerhets-SM 2019 | [Ded snek](events/2019/sakerhets-sm-2019/ded-snek/README.md) | rev | unknown | verify |
| 2020 | Midnight Sun 2020 Finals | [Ocean's Shell](events/2020/midnight-sun-finals/oceans-shell/README.md) | crypto | unknown | verify |
| 2020 | Midnight Sun 2020 Finals | [Pwn Maze](events/2020/midnight-sun-finals/pwn-maze/README.md) | pwn | unknown | build |
| 2020 | Midnight Sun 2020 Quals | [MIDI Mania](events/2020/midnight-sun-quals/midimaker/README.md) | pwn | unknown | build |
| 2020 | Midnight Sun 2020 Quals | [Starcraft](events/2020/midnight-sun-quals/starcraft/README.md) | pwn | unknown | unsupported |
| 2020 | Midnight Sun 2020 Quals | [Verifier](events/2020/midnight-sun-quals/verifier/README.md) | crypto | unknown | verify |
| 2020 | Midnight Sun 2020 Quals | [Verifier 2](events/2020/midnight-sun-quals/verifier2/README.md) | crypto | unknown | verify |
| 2020 | Midnight Sun 2020 Quals | [masterpiece](events/2020/midnight-sun-quals/masterpiece/README.md) | forensics | unknown | manual |
| 2020 | Midnight Sun 2020 Quals | [pysonIVY](events/2020/midnight-sun-quals/python-obfuscation/README.md) | rev | unknown | manual |
| 2020 | Säkerhets-SM 2020 | [Bit Snek](events/2020/sakerhets-sm-2020/bit-snek/README.md) | rev | unknown | verify |
| 2020 | Säkerhets-SM 2020 | [Copy Protection Challenge](events/2020/sakerhets-sm-2020/copy-protection/README.md) | rev | unknown | build |
| 2020 | Säkerhets-SM 2020 | [Perfecto Desk](events/2020/sakerhets-sm-2020/perfecto-desk/README.md) | web | unknown | verify |
| 2020 | Säkerhets-SM 2020 | [The Colours and the Shapes](events/2020/sakerhets-sm-2020/colour-and-shape/README.md) | web | unknown | verify |
| 2021 | Google CTF 2021 Quals | [Comlink](events/2021/google-ctf-2021-quals/hw-comlink/README.md) | hardware | unknown | verify |
| 2021 | Midnight Sun 2021 Finals | [secret-diary](events/2021/midnight-sun-finals/secret-diary/README.md) | web | unknown | verify |
| 2021 | Säkerhets-SM 2021 Final | [Birthday Card](events/2021/sakerhets-sm-2021-final/pwn-birthday-card/README.md) | pwn | unknown | verify |
| 2021 | Säkerhets-SM 2021 Final | [The Big Bad Tables](events/2021/sakerhets-sm-2021-final/crypto-whitebox/README.md) | crypto | unknown | verify |
| 2021 | Säkerhets-SM 2021 Kval | [Barad-dûr](events/2021/sakerhets-sm-2021-kval/rev-barad-dur/README.md) | rev | unknown | verify |
| 2021 | Säkerhets-SM 2021 Kval | [Durins Dörrar](events/2021/sakerhets-sm-2021-kval/rev-durins-dorrar/README.md) | rev | unknown | verify |
| 2021 | Säkerhets-SM 2021 Kval | [Gissa Talet](events/2021/sakerhets-sm-2021-kval/pwn-gissa-talet/README.md) | pwn | unknown | verify |
| 2021 | Säkerhets-SM 2021 Kval | [Isengård](events/2021/sakerhets-sm-2021-kval/rev-isengard/README.md) | rev | unknown | verify |
| 2021 | Säkerhets-SM 2021 Kval | [Kodlås](events/2021/sakerhets-sm-2021-kval/rev-kodlas/README.md) | rev | unknown | unsupported |
| 2021 | Säkerhets-SM 2021 Kval | [Mosad bild](events/2021/sakerhets-sm-2021-kval/forensics-mosad/README.md) | forensics | unknown | manual |
| 2021 | Säkerhets-SM 2021 Kval | [Spy Game](events/2021/sakerhets-sm-2021-kval/misc-spy-game/README.md) | misc | unknown | manual |
| 2022 | Google CTF 2022 Quals | [Segfault Labyrinth](events/2022/google-ctf-2022-quals/misc-segfault-labyrinth/README.md) | misc | unknown | verify |
| 2022 | Google CTF 2022 Quals | [Whitecube](events/2022/google-ctf-2022-quals/rev-whitecube/README.md) | rev | unknown | unsupported |
| 2022 | LiveCTF 2022 Finals | [Loopy Brain](events/2022/livectf-2022-finals/loopy-brain/README.md) | pwn | unknown | verify |
| 2022 | LiveCTF 2022 Finals | [No ROPlem](events/2022/livectf-2022-finals/no-roplem/README.md) | pwn | unknown | verify |
| 2022 | LiveCTF 2022 Finals | [Seek and Destroy](events/2022/livectf-2022-finals/seek-and-destroy/README.md) | pwn | unknown | verify |
| 2022 | LiveCTF 2022 Finals | [nvulns](events/2022/livectf-2022-finals/nvulns/README.md) | pwn | unknown | verify |
| 2022 | Säkerhets-SM 2022 Final | [Colours](events/2022/sakerhets-sm-2022-final/colours/README.md) | forensics | unknown | unsupported |
| 2022 | Säkerhets-SM 2022 Final | [Megahash2](events/2022/sakerhets-sm-2022-final/megahash2/README.md) | rev | unknown | verify |
| 2022 | Säkerhets-SM 2022 Final | [Rekursiv](events/2022/sakerhets-sm-2022-final/recursive/README.md) | rev | unknown | verify |
| 2022 | Säkerhets-SM 2022 Final | [XML Validator](events/2022/sakerhets-sm-2022-final/xml-validator/README.md) | web | unknown | verify |
| 2022 | Säkerhets-SM 2022 Kval | [Megahash](events/2022/sakerhets-sm-2022-kval/megahash/README.md) | rev | unknown | verify |
| 2022 | Säkerhets-SM 2022 Kval | [Patience](events/2022/sakerhets-sm-2022-kval/patience/README.md) | forensics | easy | manual |
| 2022 | Säkerhets-SM 2022 Kval | [Svinstian - Affischproblemet](events/2022/sakerhets-sm-2022-kval/svinstian/README.md) | crypto | easy | unsupported |
| 2023 | Google CTF 2023 Quals | [Mine The Gap](events/2023/google-ctf-2023-quals/misc-mine-the-gap/README.md) | misc | unknown | manual |
| 2023 | LiveCTF 2023 Finals | [The Way](events/2023/livectf-2023-finals/the-way/README.md) | rev | unknown | verify |
| 2023 | LiveCTF 2023 Quals | [Cheese and Crackers](events/2023/livectf-2023-quals/cheese-and-crackers/README.md) | rev | unknown | manual |
| 2023 | Säkerhets-SM 2023 Final | [Condolences](events/2023/sakerhets-sm-2023-final/congratulations/README.md) | rev | unknown | verify |
| 2023 | Säkerhets-SM 2023 Final | [Fixar-Frasse](events/2023/sakerhets-sm-2023-final/fixarfrasse/README.md) | web | unknown | verify |
| 2023 | Säkerhets-SM 2023 Final | [Krösus Sork](events/2023/sakerhets-sm-2023-final/krosus-sork/README.md) | web | unknown | unsupported |
| 2023 | Säkerhets-SM 2023 Kval | [Congratulations](events/2023/sakerhets-sm-2023-kval/congratulations/README.md) | rev | easy | verify |
| 2024 | Google CTF 2024 Quals | [NotObfuscated](events/2024/google-ctf-2024-quals/rev-notobfuscated/README.md) | rev | unknown | verify |
| 2024 | LiveCTF 2024 Finals | [Hercules](events/2024/livectf-2024-finals/hercules/README.md) | rev | unknown | verify |
| 2024 | LiveCTF 2024 Finals | [Lost on the Ocean](events/2024/livectf-2024-finals/lost-on-the-ocean/README.md) | rev | unknown | verify |
| 2024 | LiveCTF 2024 Finals | [Pwnamp](events/2024/livectf-2024-finals/pwnamp/README.md) | pwn | unknown | verify |
| 2024 | LiveCTF 2024 Finals | [Rather Susceptible Service](events/2024/livectf-2024-finals/rather-susceptible-service/README.md) | web | unknown | unsupported |
| 2024 | LiveCTF 2024 Finals | [Something Rotten](events/2024/livectf-2024-finals/something-rotten/README.md) | misc | unknown | verify |
| 2024 | LiveCTF 2024 Quals | [Durnk](events/2024/livectf-2024-quals/durnk/README.md) | pwn | unknown | build |
| 2024 | Säkerhets-SM 2024 Final | [Eclipse](events/2024/sakerhets-sm-2024-final/eclipse/README.md) | rev | unknown | verify |
| 2024 | Säkerhets-SM 2024 Final | [Phoning Home](events/2024/sakerhets-sm-2024-final/phoning-home/README.md) | forensics | unknown | unsupported |
| 2024 | Säkerhets-SM 2024 Final | [XYZ: Part 1](events/2024/sakerhets-sm-2024-final/xyz1/README.md) | forensics | unknown | unsupported |
| 2024 | Säkerhets-SM 2024 Final | [XYZ: Part 2](events/2024/sakerhets-sm-2024-final/xyz2/README.md) | rev | unknown | unsupported |
| 2024 | Säkerhets-SM 2024 Kval | [Flag Generator](events/2024/sakerhets-sm-2024-kval/flag-generator/README.md) | rev | unknown | verify |
| 2024 | Säkerhets-SM 2024 Kval | [Snakepit](events/2024/sakerhets-sm-2024-kval/snakepit/README.md) | rev | unknown | verify |
| 2025 | LiveCTF 2025 Finals | [Hodl](events/2025/livectf-2025-finals/hodl/README.md) | rev | unknown | verify |
| 2025 | LiveCTF 2025 Finals | [Obf the Shelf](events/2025/livectf-2025-finals/obf-the-shelf/README.md) | rev | unknown | verify |
| 2025 | LiveCTF 2025 Finals | [Share Me](events/2025/livectf-2025-finals/share-me/README.md) | rev | unknown | build |
| 2025 | LiveCTF 2025 Finals | [Try Harder](events/2025/livectf-2025-finals/try-harder/README.md) | rev | unknown | verify |
| 2025 | LiveCTF 2025 Quals | [ropably](events/2025/livectf-2025-quals/ropably/README.md) | rev | unknown | verify |
| 2025 | SCSC 2025 Final | [JeanS](events/2025/scsc-2025-final/jeans/README.md) | rev | unknown | verify |
| 2025 | SCSC 2025 Final | [Optimys](events/2025/scsc-2025-final/optimys/README.md) | rev | unknown | verify |
| 2025 | Säkerhets-SM 2025 Final | [Crackme 2](events/2025/sakerhets-sm-2025-final/crackme2/README.md) | rev | easy | verify |
| 2025 | Säkerhets-SM 2025 Final | [Premium Cryptor](events/2025/sakerhets-sm-2025-final/premium-cryptor/README.md) | pwn | easy | verify |
| 2025 | Säkerhets-SM 2025 Kval | [Crackme 1](events/2025/sakerhets-sm-2025-kval/crackme1/README.md) | rev | unknown | verify |
| 2025 | Säkerhets-SM 2025 Kval | [Great Offers](events/2025/sakerhets-sm-2025-kval/great-offers/README.md) | web | unknown | verify |
| 2025 | Säkerhets-SM 2025 Kval | [History Lesson](events/2025/sakerhets-sm-2025-kval/history-lesson/README.md) | pwn | unknown | build |
| 2025 | Säkerhets-SM 2025 Kval | [Tricky Snake](events/2025/sakerhets-sm-2025-kval/tricky-snake/README.md) | rev | unknown | verify |
| 2026 | SCSC 2026 Final | [Bark at the Moon](events/2026/scsc-2026-final/bark-at-the-moon/README.md) | rev | medium | verify |
| 2026 | SCSC 2026 Final | [Pro Gamer 2](events/2026/scsc-2026-final/pro-gamer-2/README.md) | rev | unknown | unsupported |
| 2026 | SCSC 2026 Final | [Split Brain](events/2026/scsc-2026-final/split-brain/README.md) | rev | unknown | verify |
| 2026 | Säkerhets-SM 2026 Final | [CryptoFlex 3000](events/2026/sakerhets-sm-2026-final/cryptoflex/README.md) | crypto | medium | verify |
| 2026 | Säkerhets-SM 2026 Final | [Fragmented](events/2026/sakerhets-sm-2026-final/fragmented/README.md) | rev | hard | verify |
| 2026 | Säkerhets-SM 2026 Final | [Pro Gamer](events/2026/sakerhets-sm-2026-final/pro-gamer/README.md) | rev | medium | unsupported |
| 2026 | Säkerhets-SM 2026 Kval | [Character Generator](events/2026/sakerhets-sm-2026-kval/character-generator/README.md) | rev | medium | verify |
| 2026 | Säkerhets-SM 2026 Kval | [Crystal Ball](events/2026/sakerhets-sm-2026-kval/crystal-ball/README.md) | rev | medium | verify |
| 2026 | Säkerhets-SM 2026 Kval | [Lottery](events/2026/sakerhets-sm-2026-kval/lottery/README.md) | rev | easy | verify |
| 2026 | Säkerhets-SM 2026 Kval | [Stacked](events/2026/sakerhets-sm-2026-kval/stacked/README.md) | rev | hard | verify |
<!-- END CHALLENGE INDEX -->
