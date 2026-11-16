#!/usr/bin/env bash
# Run Dagger checks for the challenges changed relative to a base ref.
#
#   scripts/ci.sh            # changes vs main (committed + uncommitted + untracked)
#   scripts/ci.sh BASE       # changes vs BASE
#   scripts/ci.sh --all      # everything
#
# Changes outside events/ (ci/, dagger.toml, ...) run every check.
# Extra arguments after -- are passed to `dagger check`.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"

python3 scripts/generate_index.py --check

base=main
all=0
extra=()
while [[ $# -gt 0 ]]; do
    case "$1" in
        --all) all=1 ;;
        --) shift; extra=("$@"); break ;;
        *) base="$1" ;;
    esac
    shift
done

if [[ $all -eq 0 ]]; then
    mapfile -t changed < <(
        {
            git diff --name-only "$(git merge-base "$base" HEAD)" HEAD
            git diff --name-only HEAD
            git ls-files --others --exclude-standard
        } | sort -u
    )
    if [[ ${#changed[@]} -eq 0 ]]; then
        echo "No changes relative to $base."
        exit 0
    fi
    for f in "${changed[@]}"; do
        case "$f" in
            events/*/*/*/*) ;;
            *.md|sources.yaml|templates/*|scripts/generate_index.py|scripts/find_author_challenges.py) ;;
            *) echo "Infrastructure change ($f): running all checks."; all=1; break ;;
        esac
    done
fi

if [[ $all -eq 1 ]]; then
    exec dagger check "${extra[@]}"
fi

mapfile -t challenges < <(printf '%s\n' "${changed[@]}" | grep '^events/' | cut -d/ -f1-4 | sort -u)
if [[ ${#challenges[@]} -eq 0 ]]; then
    echo "Only documentation changed; nothing to check."
    exit 0
fi

# Repeating a dimension flag ORs its values, but different dimensions are
# AND-ed and mixed links are rejected, so run one `dagger check` per
# collection, restricted to the changed challenges it actually contains.
listing=$(dagger check -l --all -f link 2>/dev/null)
echo "Changed: ${challenges[*]}"
status=0
dagger check --check=manifests "${extra[@]}" || status=1
for dim in ci-build ci-verification; do
    flags=()
    for c in "${challenges[@]}"; do
        grep -qE "[?&]$dim=$c(&|$)" <<<"$listing" && flags+=("--$dim=$c")
    done
    if [[ ${#flags[@]} -gt 0 ]]; then
        dagger check "${flags[@]}" "${extra[@]}" || status=1
    fi
done
exit $status
