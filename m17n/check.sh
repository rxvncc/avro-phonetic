#!/bin/sh
# Check the distributed file with the real m17n library, without installing it.
set -eu
cd "$(dirname "$0")/.."
python3 m17n/generate.py --check
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
mkdir -p "$work/.m17n.d"
cp m17n/bn-avro-phonetic.mim "$work/.m17n.d/"
flags=$(pkg-config --cflags --libs m17n-shell)
${CC:-cc} -std=c11 -Wall -Wextra m17n/keys.c $flags -o "$work/keys"
unset M17NDIR
python3 tools/reference.py --cases > "$work/reference.tsv"
HOME="$work" "$work/keys" < data/cases.tsv
HOME="$work" "$work/keys" < m17n/backspace.tsv
HOME="$work" "$work/keys" < "$work/reference.tsv"
