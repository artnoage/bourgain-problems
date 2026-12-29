#!/usr/bin/env bash
# Fetch the archived P256 source for review without running any Lean code.
set -euo pipefail

if [[ $# != 1 || -z $1 ]]; then
    echo "Usage: bash fetch-lean.sh NEW_DIRECTORY" >&2
    exit 2
fi

archive=bourgain-rudnick-nodal-width-lean.zip
sha256=fd057dc84f5a2febb95341278ede52ec9c992a4276bd08c28467c7953ac582f1

mkdir -- "$1"
cd -- "$1"
curl --fail --location --silent --show-error --proto '=https' --proto-redir '=https' \
    "https://zenodo.org/records/25675733/files/$archive" --output "$archive"
printf '%s  %s\n' "$sha256" "$archive" | sha256sum --check
unzip -q "$archive"
cd bourgain-rudnick-nodal-width-lean-47cc2b9
sha256sum --quiet --check tools/compact.sha256
printf 'Source checksums match in %s\n' "$PWD"
