#!/usr/bin/env bash
# Alchemist installer: Python venv + libraries, EPUBCheck, and the skill link.
# Safe to re-run. Usage: ./install.sh [--no-link]
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}"
EPUBCHECK_VERSION=5.4.0

echo "== python venv"
PY="$(command -v python3 || true)"
[ -n "$PY" ] || { echo "python3 not found"; exit 1; }
[ -x "$HERE/.venv/bin/python" ] || "$PY" -m venv "$HERE/.venv"
"$HERE/.venv/bin/python" -m pip install -q --upgrade pip
"$HERE/.venv/bin/python" -m pip install -q pymupdf pypdf openpyxl python-pptx pillow fonttools

echo "== EPUBCheck $EPUBCHECK_VERSION"
if [ ! -f "$HERE/tools/epubcheck-$EPUBCHECK_VERSION/epubcheck.jar" ]; then
  mkdir -p "$HERE/tools"
  tmp="$(mktemp -d)"
  curl -fsSL -o "$tmp/e.zip" "https://github.com/w3c/epubcheck/releases/download/v$EPUBCHECK_VERSION/epubcheck-$EPUBCHECK_VERSION.zip"
  "$HERE/.venv/bin/python" -m zipfile -e "$tmp/e.zip" "$HERE/tools/"
  rm -rf "$tmp"
fi
command -v java >/dev/null || echo "note: java not found; EPUBCheck needs a Java runtime (e.g. dnf install java-21-openjdk-headless)"

echo "== system tools"
for b in google-chrome google-chrome-stable chromium chromium-browser; do command -v "$b" >/dev/null && { echo "chrome: $b"; break; }; done
command -v soffice >/dev/null || echo "note: LibreOffice (soffice) not found; XLSX recalculation and PPTX/XLSX previews need it"

if [ "${1:-}" != "--no-link" ]; then
  echo "== link $SKILLS/alchemist -> $HERE"
  mkdir -p "$SKILLS"
  if [ -e "$SKILLS/alchemist" ] && [ ! -L "$SKILLS/alchemist" ]; then
    echo "$SKILLS/alchemist exists and is not a link; leaving it alone"; exit 1
  fi
  ln -sfn "$HERE" "$SKILLS/alchemist"
fi

echo "== doctor"
"$HERE/.venv/bin/python" "$HERE/scripts/alchemist.py" doctor
