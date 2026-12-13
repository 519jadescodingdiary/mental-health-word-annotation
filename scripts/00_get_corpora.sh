#!/usr/bin/env bash
# Download the Brown and Reuters corpora (NLTK data packages hosted on GitHub) into raw/.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p raw && cd raw
for c in brown reuters; do
  curl -fsSL -o "$c.zip" "https://raw.githubusercontent.com/nltk/nltk_data/gh-pages/packages/corpora/$c.zip"
  unzip -q -o "$c.zip"
done
echo "corpora ready in raw/"
