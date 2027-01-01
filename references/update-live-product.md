# Update a product that is already on sale

Use this when the user wants an older product brought up to the current standard. The title, price and web address stay the same unless the user says otherwise. The live page stays untouched until step 7.

`backup > content check > approval > rebuild files > images > listing and ZIP > full check > go-ahead > live update > public check`

## 1. Back up first

Copy the whole product folder next to the original, named `_backup-PRODUCT-DATE`. Compare the two before you change anything. Save the live description, cover links and file size too.

## 2. Check the content before the design

1. Open the official pages behind every rule, number and menu path in the product. Old sources go out of date.
2. Save a dated fact-check in `research/`: what is still right, what is wrong, what is missing, and the source for each.
3. Show the user the proposed changes in a short list and wait. Keep everything that is still correct.
4. After the yes, edit the text with **merlin**.

## 3. Rebuild the files

Rebuild the documents with **frontend-slides** in the house look (`house-style.md`, "Documents"). Then compare old and new text so that nothing is lost by accident. Run every check command. Show the user the pages.

## 4. Images

Copy the last finished Canva design once and edit that copy (`listing-images.md`). Thumbnail first, then the rest. Send the edit link. Export after approval.

## 5. Listing and ZIP

1. Rewrite the description around the approved images (`gumroad.md`).
2. Update every other listing file as well: summary, details, receipt, licence, FAQ, tags, checklist. Old page counts and dates hide there.
3. Move old covers and previews out of `gumroad/`. The backup has them.
4. Run `package` to build the new ZIP.

## 6. Full check, then stop

Compare four things with each other: images, listing text, product files, ZIP.

- File names, page counts, field counts, number of templates or situations, step times and their sum, check dates, refund period.
- Licence wording is the same in the PDF and the listing.
- The ZIP holds exactly the files in `product-files/`, byte for byte.
- Workbook results match the example in the picture. Read the cell addresses from the builder, do not guess them.

Report what passed and what nobody has tested. List exactly what will change on the live page, settings included. Wait for a clear go-ahead.

## 7. Change the live page

Everything you save here is public at once. Work in this order:

1. Collect the permanent image links in the editor and **leave that page without saving** (`gumroad-publish.md`, section 3).
2. Through the connector: description with the image links, summary, details, receipt.
3. `add_cover` with the new cover. It lands behind the old ones.
4. **Reload the editor now.** An editor opened earlier still holds the old text and would write it back when saved.
5. Remove the old covers one at a time with the small red cross on each. Check that only the new cover is left.
6. Upload the new thumbnail and wait until the spinner is gone. Save.
7. Content tab: upload the new ZIP, and check its size. Then remove the old ZIP through its three-dot menu. Save. Two ZIPs must never stay.
8. `list_files`: one file, same size in bytes as the local ZIP.

Use element references for clicks. The page moves while it loads, so a click by coordinates can miss.

## 8. Check the public page

Open it without a login and compare it with the local listing file, by script if possible: same text, same image order, one cover, right price, refund line, no marker. Read the receipt text through the connector. Then tell the user what changed, and ask them to download the ZIP once while logged in.

## Small edits to several live products

- Find every place that carries the fact first: setting, description, images, receipt, product files, on all products.
- Change one product, check it, then do the rest the same way.
- To remove or add one line, edit only that paragraph. The editor page also shows a preview with the same text, so make sure the cursor is in the editor and not in the preview. Check the paragraph and the number of images before saving.
- Compare every public page with its earlier copy: only the intended line may differ.
- Check for sales first. Buyers keep the terms they bought under.
