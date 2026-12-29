#!/usr/bin/env bash
# Fetch the archived P416 and P414 source for review without running any Lean code.
set -euo pipefail

if [[ $# != 1 || -z $1 ]]; then
    echo "Usage: bash fetch-lean.sh NEW_DIRECTORY" >&2
    exit 2
fi

archive=polynomial-preimages-lean.zip
sha256=8fe4a5f75d7e61fdc77f0e9a42b1892ea1df7c9925aa155113eda1cdb0e73caa

mkdir -- "$1"
cd -- "$1"
curl --fail --location --silent --show-error --proto '=https' --proto-redir '=https' \
    "https://zenodo.org/records/25710245/files/$archive" --output "$archive"
printf '%s  %s\n' "$sha256" "$archive" | sha256sum --check
unzip -q "$archive"
cd polynomial-preimages-lean-f8bf1de
(cd vendor && sha256sum --quiet --check OAI/SHA256SUMS)
printf 'Source checksums match in %s\n' "$PWD"
