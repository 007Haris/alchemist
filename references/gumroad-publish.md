# Gumroad: from finished files to a live listing

The fixed workflow for a new product. Claude does the uploading, the user approves. Follow the steps in order. Product already on sale? Use `update-live-product.md`.

`draft through the Gumroad connector > user logs in > upload in the browser > verify > user's go-ahead > publish > check the public page`

## What each tool can do

| Job | Tool |
|---|---|
| Draft, title, price, description, summary, tags, category, custom URL, receipt text, detail rows | Gumroad connector |
| Main cover | Connector, `add_cover` with the temporary link of a Canva export |
| Thumbnail, description images, buyer ZIP, refund policy | Gumroad's product editor in Claude's built-in browser |
| Publish | Connector, only after the go-ahead |

The connector takes public links only, never local files. It has no thumbnail or refund tool. **Never put the buyer ZIP on a public link:** anyone could take the product for free.

## 1. Create the unpublished draft

Before this: the approved PNGs in `gumroad/`, the ZIP built by `package`, and the listing files written.

1. `get_account`: read `product_creation.remaining` and `selling_status.missing`. `list_products`: make sure the product is not there already.
2. `create_draft_product` with the exact title, price in cents, currency, category, summary, tags (10 at most, 2 to 20 characters each) and the HTML description. The image markers stay in the description for now (`gumroad.md`, "Description that fits the images"). Make one draft first; do the others when it looks right.
3. `update_product`: custom URL, receipt text (500 characters at most) and detail rows.
4. Export page 1 of the Canva design and pass the download link to `add_cover` at once, because the link expires. Only the main cover goes in the cover slot. Never use these links in the description: the pictures would break later.

## 2. Open the editor

1. Open `https://gumroad.com/products/PERMALINK/edit` in the built-in browser and show the pane.
2. If the login page appears, ask the user to log in there. Never ask for or type a password. Wait until they say it is done.

## 3. Upload the description images

1. Find the file inputs (`find` with `type="file"`). The first one, in the description toolbar, takes images. Upload the `description-N.png` files one at a time with `file_upload`. It cannot run inside a browser batch.
2. Read the `src` of each new picture in the editor. They are permanent `public-files.gumroad.com` links. One editor page can collect the images of several products.
3. Match every link to its local file by comparing the pictures, not by upload order.
4. **Do not save this page.** It is only for collecting links, and the pictures sit in the wrong places.
5. `update_product` with the full description, each marker replaced by `<figure><img src="LINK"></figure>`.
6. Reload the editor. Check that every description image is there, in the right order, with no marker left.

Selecting and deleting marker lines in the editor is unreliable. Use the links.

## 4. Thumbnail, refund and ZIP

1. Product tab: upload `thumbnail.png` in the Thumbnail section's file input.
2. Settings: turn on "Specify a refund policy for this product" and choose the period the listing promises. It starts at 30 days; the house default is 14, so change it and read it back (`gumroad.md`, "Refund policy").
3. "Save and continue". On a draft this saves and opens the Content tab. It does not publish.
4. Content tab: upload `deliverables/PRODUCT.zip`. Wait until its name and size show.
5. Click "Save changes" by its element reference. **The Publish button sits right beside it.** Never click there by coordinates.
6. `list_files`: the ZIP is there and its size in bytes equals the local file.

The browser upload tool takes 10 MB per file. For a larger ZIP, ask the user to upload it.

## 5. Verify, then ask

Check the saved draft against the files, not against memory.

- **Draft:** title word for word, description text, price, tags (Gumroad reorders them), receipt, details, one cover, every description image in order, thumbnail, refund period, ZIP size, still unpublished.
- **Claims:** unpack the buyer ZIP. Every listed file is there. Page counts, fillable fields, word and template counts match. Step times add up to the time in the title. Recalculated workbook values match the example numbers in the pictures.
- **Preview:** open the editor's Preview. Gumroad shortens long descriptions: buyers see the opening and the top of image 1, then "Read more".

Give the user the draft links, the results, and what you could not verify (untimed time claims, AI skill not tested, logo risk). Then stop. The user looks at the drafts.

## 6. Publish after the go-ahead

1. Publish only when the user clearly says so for these products. "Create the draft" or "upload it" is not a go-ahead.
2. Read the drafts once more; the user may have changed something. If a check fails, do not publish that product. Report it.
3. `publish_product` for each one.
4. Open every public page without a login: page loads, title, price, refund line, every description image, no marker, no "not currently for sale".
5. Report the live links. Suggest that the user opens one product while logged in and downloads the ZIP. Posting launch copy needs its own yes.

## Editor facts

- Changes made through the connector do not show in an editor tab that is already open. Reload before you save there, or the old text goes back.
- The editor shows a live preview with the same words. A search finds both copies; the first is normally the editor.
- Gumroad help pages load by script. If a fetch returns only the title, open them in the browser with the full address, for example `help/article/51-what-is-gumroads-refund-policy`.

## If something is missing

- **No browser login:** leave the markers in. The user deletes each yellow line and inserts the picture with the same number, then adds the thumbnail, ZIP and refund policy from `gumroad-upload-checklist.md`.
- **No connector:** do everything in the editor, or hand over the checklist.
- **Connection lost midway:** read every draft again and redo only what is missing.
