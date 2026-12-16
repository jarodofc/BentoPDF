#!/usr/bin/env bash
set -euo pipefail
umask 022
cd -- "$(dirname -- "$0")"
stage="$(mktemp -d .bento-build.XXXXXX)"
trap 'rm -rf -- "$stage"' EXIT
archive="$stage/bentopdf-simple-2.8.12.zip"
curl --fail --location --silent --show-error --proto '=https' --proto-redir '=https' --tlsv1.2 --retry 3 --connect-timeout 30 --max-time 300 --max-filesize 150000000 --output "$archive" 'https://github.com/alam00000/bentopdf/releases/download/v2.8.12/dist-simple-2.8.12.zip'
test "$(wc -c < "$archive" | tr -d '[:space:]')" = 134181686
printf '%s  %s\n' '6a8dde12dde0feb834a2bcd3d8d2f63eeda784fa3644b20a8b904a0d43c67334' "$archive" | sha256sum -c -
python3 -m unittest discover -s tests -p 'test_*.py'
python3 prepare_release.py "$archive" "$stage/dist"
test -s "$stage/dist/index.html"
test -d "$stage/dist/assets"
test -s "$stage/dist/zentra/theme.css"
# Keep the existing output until the new release passes all checks.
if [ -e dist ] || [ -L dist ]; then mv -- dist "$stage/previous"; fi
if ! mv -- "$stage/dist" dist; then
  if [ -e "$stage/previous" ] || [ -L "$stage/previous" ]; then mv -- "$stage/previous" dist; fi
  exit 1
fi
printf 'Verified BentoPDF Simple v2.8.12 with Zentra overlay; %s static files\n' "$(find dist -type f | wc -l)"
