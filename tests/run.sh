#!/usr/bin/env bash
# End-to-end test: builds a complete sample product from the shipped templates into a temp dir,
# runs every checker, then confirms package catches broken input. Exit 0 = all passed.
# Usage: tests/run.sh [--keep]
set -uo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PY="$HERE/.venv/bin/python"
A="$PY $HERE/scripts/alchemist.py"
TMP="$(mktemp -d -t alchemist-test-XXXX)"
export ALCHEMIST_OUT="$TMP"
pass=0 fail=0
t() { local name="$1"; shift; if out="$("$@" 2>&1)"; then echo "PASS $name"; pass=$((pass+1)); else echo "FAIL $name"; echo "$out" | tail -8 | sed 's/^/    /'; fail=$((fail+1)); fi; }
tf() { local name="$1"; shift; if "$@" >/dev/null 2>&1; then echo "FAIL $name (expected failure)"; fail=$((fail+1)); else echo "PASS $name"; pass=$((pass+1)); fi; }

P="$($A init "Price It Right")"
cp -r "$HERE/templates/book/." "$P/"
cp "$HERE/templates/planner.html" "$HERE/templates/xlsx_builder.py" "$HERE/templates/pptx_builder.py" "$P/src/"

t doctor              $A doctor
t "book pdf+epub"     $A book "$P/book.json" -o "$P/product-files" --epub --fillable
t "pdf-check book"    $A pdf-check "$P/product-files/price-it-right.pdf" --size 6x9
t "epub-check"        $A epub-check "$P/product-files/price-it-right.epub"
t "planner fillable"  $A pdf "$P/src/planner.html" -o "$P/product-files/weekly-planner.pdf" --fillable
t "pdf-check planner" $A pdf-check "$P/product-files/weekly-planner.pdf" --size letter
t "planner 27 fields" bash -c "$A pdf-check '$P/product-files/weekly-planner.pdf' | grep -q '\"form_fields\": 27'"
t "xlsx build"        $PY "$P/src/xlsx_builder.py" "$P/product-files/pricing-calculator.xlsx"
t "xlsx math"         $A xlsx-check "$P/product-files/pricing-calculator.xlsx" --set "Inputs!C5=49" --expect "Dashboard!C5=43.6" --expect "Dashboard!C6=23" --expect "Dashboard!E13=61"
t "xlsx floor rule"   $A xlsx-check "$P/product-files/pricing-calculator.xlsx" --set "Inputs!C5=9" --expect "Dashboard!C8=Below \$19 floor"
t "pptx build"        $PY "$P/src/pptx_builder.py" "$P/product-files/pricing-workshop.pptx"
t "pptx-check"        $A pptx-check "$P/product-files/pricing-workshop.pptx"
t "cover 16:9"        $A png "$P/design/cover.html" -o "$P/gumroad/cover-image.png" --size 1280x720
t "thumbnail"         $A png "$P/design/cover.html" -o "$P/gumroad/thumbnail.png" --size 1200x1200
t "previews"          $A previews "$P/product-files/price-it-right.pdf" -o "$P/product-files/price-it-right-previews" --pages 1,5,9
sed 's#NAME-previews#price-it-right-previews#g' "$HERE/templates/preview.html" > "$P/design/preview.html"
t "preview image"     $A png "$P/design/preview.html" -o "$P/gumroad/preview-images/01-inside.png" --size 1280x720
sed 's#page-009#page-099#' "$P/design/preview.html" > "$P/design/preview-bad.html"
tf "png rejects missing image" $A png "$P/design/preview-bad.html" -o "$TMP/bad.png" --size 1280x720
rm "$P/design/preview-bad.html"
mv "$P/product-files/price-it-right-previews" "$TMP/previews-scratch"

G="$P/gumroad"
printf 'Price It Right: The Pricing Kit for Small Digital Products\n' > "$G/product-title.md"
cat > "$G/listing-description.md" <<'EOF'
Set a price for your ebook, template or planner in one afternoon, with numbers you can defend.

## What is inside
- Price It Right guide (PDF and EPUB): how to price from the outcome, the cost of the problem and the market band.
- Fillable pricing worksheet and weekly planner (PDF).
- Pricing calculator (XLSX): enter a price and a monthly goal, see sales needed at each price.
- Workshop slides (PPTX) with speaker notes.

## Who it is for
Creators selling their first or second digital product on Gumroad.

## FAQ
**Does the calculator work in Google Sheets?** Yes. Upload the XLSX and open it with Sheets.
EOF
printf 'pricing, digital products, gumroad, ebook, calculator, worksheet, creator tools\n' > "$G/tags.md"
printf 'Price: $27. One bundle: guide, worksheets, calculator and slides.\n' > "$G/pricing.md"
printf '1. Name\n2. Price\n3. Upload deliverables/price-it-right.zip\n4. Cover and thumbnail\n5. Description\n' > "$G/gumroad-upload-checklist.md"

t "lint listing"      $A lint "$G/listing-description.md"
t "package"           $A package "$P"
t "zip built"         test -s "$P/deliverables/price-it-right.zip"

# negative tests: the checkers must catch these
t "one buyer zip only" bash -c "[ \$(ls '$P/deliverables'/*.zip | wc -l) -eq 1 ]"
echo "TODO write this" >> "$G/listing-description.md"
tf "package rejects placeholder" $A package "$P" --no-zip
sed -i '$d' "$G/listing-description.md"
$A png "$P/design/cover.html" -o "$G/thumbnail.png" --size 1200x800 >/dev/null 2>&1
tf "package rejects non-square thumbnail" $A package "$P" --no-zip
printf '<p>Visit https://fill.field/x</p><a href="https://fill.field/name">x</a>' > "$TMP/dead.html"
$A pdf "$TMP/dead.html" -o "$TMP/dead.pdf" >/dev/null 2>&1
tf "pdf-check rejects unconverted fill links" $A pdf-check "$TMP/dead.pdf"

echo "---- $pass passed, $fail failed  (output: $TMP)"
[ "${1:-}" = "--keep" ] || { [ $fail -eq 0 ] && rm -rf "$TMP"; }
[ $fail -eq 0 ]
