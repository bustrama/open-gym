#!/bin/sh
# Downloads the files of the 3D exercises (~185 MB) into the folder that is given, from the commit
# named in data-commit next to this script. Does nothing when that very commit is already there, so
# it can run on every start; after an update that names another one it brings the folder up to date.
# They are on a branch of their own, ex3d-data, so that the code stays small.
#
#   scripts/ex3d/fetch-data.sh media/ex3d
#
# A failed download is no reason to keep the app from starting: the exercises then show their GIF,
# and the next start tries again.
set -u
out=${1:?which folder?}
want=$(cat "$(dirname "$0")/data-commit")
repo=${EX3D_REPO:-https://github.com/bustrama/open-gym}
if [ "$(cat "$out/.commit" 2>/dev/null)" = "$want" ]; then
  echo "✓ 3D exercises already present — skipping download."
  exit 0
fi
echo "↓ Downloading the 3D exercises (~185 MB, once per version of them)…"
echo "  MIT: github.com/cihataykas/talktofit-3d-exercises and gym3d. Details in NOTICE.md."
mkdir -p "$out"
tmp=$(mktemp -d)
trap 'rm -rf "${tmp:?}"' EXIT
export GIT_DIR="$tmp/git" GIT_WORK_TREE="$out"
if git init -q && git fetch -q --depth 1 "$repo" "$want" && git checkout -q -f FETCH_HEAD; then
  # What the new version no longer has. Only in a folder that this script filled before.
  if [ -f "$out/.commit" ]; then git clean -fdq -e .commit; fi
  echo "$want" > "$out/.commit"
  echo "✓ 3D exercises ready ($(ls "$out/clips" | wc -l) clips)."
else
  echo "✗ The 3D exercises could not be downloaded; the app shows the GIFs until the next start."
fi
exit 0
