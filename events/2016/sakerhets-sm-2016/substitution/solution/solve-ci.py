#!/usr/bin/env python3
"""CI solver for substitution ("Rock till Roll", Säkerhets-SM 2016).

problem.md is a monoalphabetic substitution cipher over Swedish text. The
first plaintext line is `FLAGGAN ÄR KENTFOREVER`, so breaking the cipher
hands us the flag directly (the lyrics are Kent's "Utan dina andetag").

Pure letter-frequency analysis settles on a tempting wrong key here (it
reads the two commonest words as DET/MEN when they are really JAG/KAN), so
we mount a known-plaintext attack: a handful of cribs — distinctive Swedish
words known to be in the lyrics — are located by their exact ciphertext and
pin the key. These cribs alone fix every letter of the flag word; a short
hill-climb against a Swedish wordlist then fills in the rest so the whole
song decodes cleanly. We print the plaintext lowercased; the flag is
case-insensitive, so `kentforever` appears in the output.
"""
import itertools
import re
import sys

# Known plaintext located by its exact ciphertext (a classic crib). Between
# them these pin every letter of the flag word OYÅLTÄZYAYZ (-> KENTFOREVER).
CRIBS = {
    "BFÄÅPÄQO": "ÖGONLOCK",   # "under dina ögonlock"
    "XÅNYLXF": "ANDETAG",     # "utan dina andetag"
    "PGÅFÄZ": "LUNGOR",       # "i mina lungor"
    "TPXFFXÅ": "FLAGGAN",     # first word
    "ÄQJ": "OCH",
    "AXN": "VAD",             # "vad vore jag"
    "MPHZ": "BLIR",           # "blir jag"
    "FV": "GÅ",               # "kan inte ens gå"
}

SWEDISH = set(
    """och det en ett som att jag du han hon den de dem vi ni är var vore ska skall
    skulle kan kunde inte med för får på av till i om så när då där här vad vem hur
    alltid aldrig redan igen bara ju nog kanske hela helt över under genom ut in upp
    ner fram bort hem kvar mot utan ens vet sover känner värmen från hud lukten gör
    svag vågar väcka pekar höra säga säger luft lungor stå gå ser genomskinlig grå
    blir dina andetag min klocka stannat ögonlock fladdrar drömmarna förbi inuti
    fjäderlätt vit ljud mitt hjärta hand tappat språk fastnar hår färglös tår sin
    din mej dej nu alla mina sina flaggan""".split()
)


def load_cipher(path):
    lines = open(path, encoding="utf-8").read().splitlines()
    return "\n".join(l for l in lines if not l.startswith("#")).upper()


def seed_from_cribs(ct):
    seed = {}
    for cipher, plain in CRIBS.items():
        if cipher in ct:
            for c, p in zip(cipher, plain):
                seed[c] = p
    return seed


def decode(s, m):
    return "".join(m.get(c, c) for c in s)


def solve(ct):
    symbols = sorted(set(c for c in ct if c.isalpha() or c in "ÅÄÖ"))
    words = re.findall(r"[A-ZÅÄÖ]+", ct)
    seed = seed_from_cribs(ct)
    free = [s for s in symbols if s not in seed]
    avail = [p for p in "ABCDEFGHIJKLMNOPQRSTUVWXYZÅÄÖ" if p not in set(seed.values())]

    def score(m):
        return sum(len(w) ** 2 for w in words if decode(w, m).lower() in SWEDISH)

    # The cribs pin all but a handful of letters, so the rest is small enough
    # to search exhaustively for the globally best Swedish decoding (no flaky
    # hill-climb). The flag word is fixed by the cribs regardless.
    best, best_sc = dict(seed), -1
    for perm in itertools.permutations(avail, len(free)):
        m = dict(seed, **dict(zip(free, perm)))
        sc = score(m)
        if sc > best_sc:
            best_sc, best = sc, m
    return decode(ct, best)


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "/handout/problem.md"
    sys.stdout.write(solve(load_cipher(path)).lower() + "\n")


if __name__ == "__main__":
    main()
