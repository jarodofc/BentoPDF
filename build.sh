#!/usr/bin/env bash
set -euo pipefail
umask 022
archive="$(mktemp -t bentopdf-simple-2.8.12.XXXXXX.zip)"
trap 'rm -f "$archive"' EXIT
curl --fail --location --silent --show-error --retry 3 --connect-timeout 30 --max-time 300 --output "$archive" 'https://github.com/alam00000/bentopdf/releases/download/v2.8.12/dist-simple-2.8.12.zip'
printf '%s  %s\n' '6a8dde12dde0feb834a2bcd3d8d2f63eeda784fa3644b20a8b904a0d43c67334' "$archive" | sha256sum -c -
rm -rf dist
mkdir -p dist
unzip -q "$archive" -d dist
test -s dist/index.html
test -d dist/assets
if [ ! -f dist/LICENSE ]; then cp LICENSE dist/LICENSE; fi
cp SOURCE.txt dist/SOURCE.txt
printf 'Verified official BentoPDF Simple v2.8.12; %s static files\n' "$(find dist -type f | wc -l)"
