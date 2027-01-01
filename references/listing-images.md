# Main cover and description images: the fixed template

Approved standard. Every digital product image keeps this look. Copy the last finished design, then change only the colours, the words and the topic graphics. Which images a product needs is decided per product ("Choose the images"). The thumbnail has its own recipe in `thumbnail-box.md`.

Built in Canva from native shapes, text and real product pages. No AI generation, no limited credits, no download before the user says so.

There is no carousel. On Gumroad the main cover is the only image in the cover slot, and the other images sit inside the description, each beside the text it supports (`gumroad.md`).

## One theme for everything

- One Canva design per product holds every page, extra images included. Thumbnail, cover, description images and the product documents share one palette, one box and one set of fonts.
- Take the colours from the thumbnail once it is approved. Do not pick new ones for the other pages.
- In a set of products, the layout stays the same. Each product gets its own hue, box art and topic graphic.
- 1280x720. Pale background in the product's hue, two soft white circles, a darker floor band, soft shadows.
- Anton capitals for headlines, Montserrat for everything else. The headline is two parts: plain ink text, then the key phrase in an accent pill.
- White rounded cards, green ticks, red crosses, a dark rounded strip near the bottom, and a small "Independent guide" line under it.

## Choose the images

The thumbnail and the main cover are always made. The seven description images below are the standard set, not a quota. Before designing, check each one against the product:

- **Leave out** an image that does not apply. No spreadsheet means no spreadsheet image. Never invent content to fill a page.
- **Replace** it when the product needs something else there, such as a before and after, a sample template or a filled-in example.
- **Add** one or two when the product needs them. Put them in the same Canva design, in the same style.
- Number the files in the order they appear in the description, with no gaps: `description-1.png`, `description-2.png` and so on.
- Tell the user in one line what you left out, replaced or added, and why. Then keep the description in step: every image has its section, and a dropped image takes its section with it.

## The standard pages

| Canva page | File | Content |
|---|---|---|
| 1 | `main-cover-image.png` | Main cover: the thumbnail's 3D box on the right, and on the left a two-line headline, three or four ticked benefits and the dark strip |
| 2 | `description-1.png` | The problem: four crossed cards, plus a panel with one big example number and two bars |
| 3 | `description-2.png` | "Everything inside the kit": eight cards with file type, name and one fact |
| 4 | `description-3.png` | The timed steps, a time bar drawn to scale, and what the buyer finishes with |
| 5 | `description-4.png` | A spreadsheet window with example rows and verdict pills |
| 6 | `description-5.png` | Three real product pages, tilted, each with a label |
| 7 | `description-6.png` | The guide cover with a topic graphic filling the space under its title, eight topics it teaches, and the AI helper card |
| 8 | `description-7.png` | The cover's box again, with "This kit is made for you if": three ticks and one cross |
| 9 | `thumbnail.png` | The 1200x1200 product box |

Finish the product files first. Pages 3, 5, 6 and 7 show real contents, so a later change to the files means updating those pages too. With a different set, the page and file numbers shift; the thumbnail stays the last page.

## Fill the guide cover on page 7

Never leave a large empty area on any page. The plain guide cover has one under its title, so add a small graphic there that repeats the idea on the product's box: a verdict table, a search bar, a video player, a phone with script cards, a price label. Tilt it with the cover.

Run this after the page 7 code, with `P` set to that page and `F` to the font. `x` and `y` are in the cover's own 350x500 space.

```js
const A=-5,r=A*Math.PI/180,co=Math.cos(r),si=Math.sin(r);
const g=(x,y)=>[275+(x-175)*co-(y-250)*si,342+(x-175)*si+(y-250)*co];
const S=(x,y,w,h,color,o={})=>{const [a,b]=g(x+w/2,y+h/2);ops.push(add_shape({page_id:P,left:a-w/2,top:b-h/2,width:w,height:h,color,rotation:A,...o}))};
const T=(x,y,w,text,fs,color,o={})=>{const h=fs*1.2,[a,b]=g(x+w/2,y+h/2);ops.push(add_text({page_id:P,left:a-w/2,top:b-h/2,width:w,text,font_size:fs,line_height:1.2,color,font_ref:F,text_align:'start',rotation:A,...o}))};
// Panel under a 3-line title: S(30,142,286,132,...). Under a 4-line title: S(30,164,286,111,...).
// Shadow: same size at +4,+5, opacity .45. Both use corner_rounding 12.
```

- Canva makes every shape at least 8 px high. Use `add_line` for dividers and strike-throughs.
- Check the render: the graphic stays inside the coloured area, below the title, with nothing cut off.
- The picture should match the real guide cover. Put the same graphic on the PDF cover, or tell the user that they differ.

## Truth rules

- Take every number from the built files: page counts, field counts, and recalculated workbook values. Mark the spreadsheet "EXAMPLE DATA" and the number panel as an example.
- Say "Type into the PDF" only if the PDFs shown have form fields.
- Call the time a planning estimate unless someone has timed it.
- No ratings, sales counts or badges that are not real.

## Method: copy a finished design and edit it

This is the default. It is faster than drawing, keeps the theme the same, and leaves the user one file to check.

1. Find the newest approved design that uses this template. Copy it once with `copy-design`. Never edit the original, and never start a second project for the same product. Every later change goes into this one copy.
2. Rename the copy after the new product.
3. Edit the thumbnail page first. Send the link and wait for approval.
4. Upload real page images of the new product to Canva.
5. Open one transaction. Read the element ids of each page: run code that throws the output of `describe_page()` as an error. Nothing changes and the answer stays short.
6. Match ids to meaning. Elements keep the order in which the code below creates them, so a list of new words and colours in that order lines up with the ids. Stop if the counts differ.
7. Add a temporary blank page and send all edits in one call with `page_index` on that page. The reply describes only the blank page, which saves a lot of tokens.
   - Words: `replace_text`, then `format_text`. Colours: `recolor`. Product pages: `update_fill`. Pills: `resize`, then `move`.
   - Remove the old topic graphic and logo from the box, then add the new ones. Box art on the cover and the last description image must match the approved thumbnail.
   - `move` on a tilted element sets the top left of its tilted outline. For a box `w` by `h` tilted by `a`, subtract `(w*cos a + h*sin a - w)/2` from left and `(w*sin a + h*cos a - h)/2` from top (`a` positive).
8. Look at every page with `read-design`, field `thumbnails` and the transaction id. Zoom in on the box. Search for words, colours and logos left over from the old product.
9. Remove the blank page and commit in a separate call.
10. Send the **edit** link (`edit_url`), never the view link. The user must be able to change everything, so use native shapes and text only. Product page pictures can be swapped, not edited.

The connector cannot delete a design. If an extra copy exists by mistake, rename it "DELETE ME" and ask the user to delete it.

If a transaction expires or an edit fails, start a new one and read the page ids again. Nothing is saved until the commit.

## Method: build from nothing

Only when there is no finished design to copy, or for a new page type.

1. Get the thumbnail approved, then the cover. Only then build pages 2 to 8.
2. Add six blank 1280x720 pages and one duplicate of the cover. Commit, then read the page ids.
3. Upload real page images of the product to Canva.
4. Open a new transaction. Fill in `C`, `D`, `G` and `THUMBNAIL_PAGE_ID`, then run the code once with `page_index` set to the duplicated cover.
5. Look at the rendered thumbnail of every page. Overlap warnings are normal; cut-off or colliding text is not.
6. Commit in a separate call and share the link for review.
7. To fix one page later, edit only that page in the same design, look at the render, commit, then export and replace only that file.

## Inputs

- `C`: colours. `bg, fl` (floor), `sh` (shadow), `ink, ac` (accent), `at` (text on accent), `tk` (tick), `mu` (muted text), `soft` (table header), `bad` (crosses, big number), `alt, altT` (second step colour and its text; same as `ac, at` unless `ac` equals `ink`).
- `G`: page ids of pages 2 to 7, then the duplicated cover.
- `D`: the words. `a` and `b` are the two headline parts; `strip` is the dark strip.

```js
const D={brand:'Platform',
 p2:{a,b,rows:[[title,sub]],lab,big,sub,bars:[[label,value,ratio,color]],note,strip}, // 4 rows, 2 bars, ratio 0-1
 p3:{a,b,items:[[type,name,desc]],strip},                                             // 8 items
 p4:{a,b,steps:[[minutes,name,desc]],fin,strip},                                      // 4 or 5 steps
 p5:{a,b,file,cols:[],rows:[[c1,c2,c3,c4,verdict,'g']],strip},                        // 5 cols, 4-5 rows; g, r or y
 p6:{a,b,im:[[mediaId,label]],strip},                                                 // 3 images
 p7:{img,a,b,t:[],ai,ai2},                                                            // 8 topics
 p8:{a,b,yes:[],no,strip}};                                                           // 3 ticks
```

## Code

The page 8 block removes the cover's left column by its exact positions. If the cover was laid out differently, change that filter.

```js
const ops=[],F='YACgEcYqQ-A,0',M=search_fonts('montserrat')?.fontRef||'YACgEZ1cb1Q,0';let P;
const R=(l,t,w,h,color,o={})=>ops.push(add_shape({page_id:P,left:l,top:t,width:w,height:h,color,...o}));
const X=(l,t,w,text,fs,color,o={})=>ops.push(add_text({page_id:P,left:l,top:t,width:w,text,font_size:fs,color,line_height:1.2,text_align:'start',font_ref:M,font_weight:'bold',...o}));
const A=(l,t,w,text,fs,color,o={})=>ops.push(add_text({page_id:P,left:l,top:t,width:w,text,font_size:fs,color,line_height:1.2,text_align:'start',font_ref:F,...o}));
const L=(a,b,c,d,color,w=4)=>ops.push(add_line({page_id:P,start_left:a,start_top:b,end_left:c,end_top:d,weight:w,color}));
const E=(l,t,w,h,color,op=1)=>R(l,t,w,h,color,{shape:'ellipse',opacity:op});
const card=(l,t,w,h,color='#ffffff',r=18)=>{R(l+5,t+8,w,h,C.sh,{corner_rounding:r,opacity:.16});R(l,t,w,h,color,{corner_rounding:r})};
const tick=(x,y,s=34)=>{E(x,y,s,s,C.tk);const k=s/40;L(x+10*k,y+21*k,x+17*k,y+28*k,'#ffffff',4*k);L(x+17*k,y+28*k,x+30*k,y+13*k,'#ffffff',4*k)};
const cross=(x,y,s=40)=>{E(x,y,s,s,C.bad);const q=s*.31;L(x+q,y+q,x+s-q,y+s-q,'#ffffff');L(x+s-q,y+q,x+q,y+s-q,'#ffffff')};
const base=p=>{P=p;ops.push(set_background({page_id:P,color:C.bg}));R(0,0,1280,720,C.bg);E(140,-140,1000,1000,'#ffffff',.28);E(270,-10,740,740,'#ffffff',.35);R(0,569,1280,151,C.fl)};
const head=(a,b)=>{const wa=a.length*25,wb=b.length*25+52,x=(1280-wa-22-wb)/2;A(x-20,34,wa+22,a,58,C.ink,{text_align:'end'});R(x+wa+22,30,wb,80,C.ac,{corner_rounding:18});A(x+wa+22,35,wb,b,58,C.at,{text_align:'center'})};
const foot=s=>{R(290,622,700,48,C.ink,{corner_rounding:24});X(290,634,700,s,19,'#ffffff',{text_align:'center'});X(290,684,700,`Independent guide. Not made or endorsed by ${D.brand}.`,13,C.mu,{text_align:'center'})};
{const d=D.p2;base(G[0]);head(d.a,d.b);d.rows.forEach((r,i)=>{const y=142+i*114;card(56,y,600,98);cross(78,y+27,44);X(144,y+18,500,r[0],25,C.ink);X(144,y+54,500,r[1],17,C.mu,{font_weight:'normal'})});
card(700,142,524,440);X(736,166,452,d.lab,15,C.mu);A(736,188,452,d.big,112,C.bad);X(736,326,452,d.sub,22,C.ink);d.bars.forEach((b,i)=>{const y=378+i*70;X(736,y,300,b[0],17,C.ink);X(1008,y,180,b[1],17,C.ink,{text_align:'end'});R(736,y+28,452,22,'#dfe5ee',{corner_rounding:11});R(736,y+28,452*b[2],22,b[3],{corner_rounding:11})});X(736,532,452,d.note,16,C.mu,{font_weight:'normal'});foot(d.strip)}
{const d=D.p3;base(G[1]);head(d.a,d.b);d.items.forEach((r,i)=>{const x=56+(i%4)*298,y=138+Math.floor(i/4)*232;card(x,y,274,214);R(x+20,y+20,r[0].length*9.6+26,30,i==7?C.alt:C.ink,{corner_rounding:15});X(x+20,y+27,r[0].length*9.6+26,r[0],13,i==7?C.altT:'#ffffff',{text_align:'center'});A(x+214,y+14,42,String(i+1),32,C.fl,{text_align:'end'});X(x+20,y+66,238,r[1],21,C.ink);X(x+20,y+134,238,r[2],16,C.mu,{font_weight:'normal'})});foot(d.strip)}
{const d=D.p4,n=d.steps.length,w=(1168-(n-1)*18)/n,tot=d.steps.reduce((s,r)=>s+r[0],0);base(G[2]);head(d.a,d.b);d.steps.forEach((r,i)=>{const x=56+i*(w+18);card(x,142,w,268);E(x+w/2-50,160,100,100,i%2?C.alt:C.ink);A(x+w/2-50,172,100,String(r[0]),46,i%2?C.altT:'#ffffff',{text_align:'center'});X(x+w/2-50,226,100,'MIN',13,i%2?C.altT:'#ffffff',{text_align:'center'});X(x+10,276,w-20,r[1],20,C.ink,{text_align:'center'});X(x+14,324,w-28,r[2],16,C.mu,{font_weight:'normal',text_align:'center'})});
let x=56;d.steps.forEach((r,i)=>{const q=1168*r[0]/tot;R(x+2,436,q-4,34,i%2?C.alt:C.ink,{corner_rounding:8});X(x,443,q,r[0]+' min',16,i%2?C.altT:'#ffffff',{text_align:'center'});x+=q});
card(56,494,1168,88);tick(80,517,42);X(140,508,1060,'YOU FINISH WITH',15,C.tk);X(140,532,1060,d.fin,24,C.ink);foot(d.strip)}
{const d=D.p5,cx=[84,500,660,850,1030],cw=[406,150,180,170,166];base(G[3]);head(d.a,d.b);card(56,136,1168,446);R(56,136,1168,52,C.ink,{corner_rounding:18});R(56,164,1168,24,C.ink);['#ff5f57','#febc2e','#28c840'].forEach((c,i)=>E(80+i*24,155,14,14,c));X(170,150,700,d.file,18,'#ffffff');X(900,152,300,'EXAMPLE DATA',14,'#ffffff',{text_align:'end'});R(56,188,1168,44,C.soft);d.cols.forEach((c,i)=>X(cx[i],201,cw[i],c,15,C.mu,{text_align:i==4?'center':'start'}));
const h=340/d.rows.length;d.rows.forEach((r,i)=>{const y=236+i*h;if(i)R(76,y,1128,1.5,'#dfe5ee');for(let k=0;k<4;k++)X(cx[k],y+h/2-14,cw[k],r[k],22,C.ink,k?{font_weight:'normal'}:{});const c={g:'#2f9e62',r:C.bad,y:'#8a94a6'}[r[5]];R(1030,y+h/2-20,166,40,c,{corner_rounding:20});X(1030,y+h/2-10,166,r[4],r[4].length>10?14:17,'#ffffff',{text_align:'center'})});foot(d.strip)}
{const d=D.p6;base(G[4]);head(d.a,d.b);d.im.forEach((m,i)=>{const x=[92,474,856][i],y=[152,138,152][i],r=[-4,0,4][i];R(x+8,y+12,332,430,C.sh,{rotation:r,opacity:.2});R(x-2,y-2,336,434,'#ffffff',{rotation:r});ops.push(add_image({page_id:P,media_id:m[0],left:x,top:y,width:332,height:430,rotation:r,alt_text:m[1]}))});d.im.forEach((m,i)=>{const x=[92,474,856][i]+36;R(x,536,260,48,C.ac,{corner_rounding:24});X(x,548,260,m[1],19,C.at,{text_align:'center'})});foot(d.strip)}
{const d=D.p7;base(G[5]);E(60,586,430,50,C.sh,.2);R(112,104,350,500,C.sh,{rotation:-5,opacity:.25});ops.push(add_image({page_id:P,media_id:d.img,left:100,top:92,width:350,height:500,rotation:-5,alt_text:'Guide cover'}));A(540,48,700,d.a,64,C.ink);const wb=d.b.length*28+56;R(534,134,wb,90,C.ac,{corner_rounding:20});A(534,140,wb,d.b,64,C.at,{text_align:'center'});d.t.forEach((s,i)=>{const x=540+(i%2)*348,y=254+Math.floor(i/2)*58;tick(x,y,36);X(x+50,y+5,296,s,21,C.ink)});card(540,496,684,104,C.ink);X(568,516,630,d.ai,19,'#ffffff');X(568,560,630,d.ai2,15,'#d5dcea',{font_weight:'normal'});X(540,684,684,`Independent guide. Not made or endorsed by ${D.brand}.`,13,C.mu)}
{P=G[6];const pg=describe_page(),els=Array.isArray(pg)?pg:(pg.elements||[]);els.forEach(e=>{const rot=e.rotation||0,l=e.left,t=e.top;if(e.type==='line'||(!rot&&((l===56&&[58,288,354,420,486,590,602].includes(t))||(l===50&&(t===150||t===153))||l===112||(l===58&&t===668))))ops.push(remove({locator_id:e.locator_id||e.id}))});
const d=D.p8;A(56,58,570,d.a,70,C.ink);const w=d.b.length*30+60;R(50,150,w,96,C.ac,{corner_rounding:20});A(50,153,w,d.b,70,C.at,{text_align:'center'});d.yes.forEach((s,i)=>{const y=276+i*74;tick(56,y+8,40);X(112,y,500,s,22,C.ink,{line_height:1.25})});cross(56,508,40);X(112,516,510,d.no,19,C.mu);R(56,590,590,50,C.ink,{corner_rounding:25});X(56,602,590,d.strip,20,'#ffffff',{text_align:'center'});X(58,668,590,`Independent guide. Not made or endorsed by ${D.brand}.`,14,C.mu);
ops.push(reorder_page({page_id:G[6],anchor_page_id:G[5],position:'after'}));ops.push(reorder_page({page_id:THUMBNAIL_PAGE_ID,anchor_page_id:G[6],position:'after'}))}
return ops;
```

## Download, after approval only

1. Export the design as PNG at its own size. The links are long and expire, so copy them whole. If one page fails, export that page again.
2. Save every file in the product's `gumroad/` folder with the names in "The standard pages".
3. Check that the number of files matches the design, that the sizes are 1280x720 and 1200x1200, and look at each one.
4. Next step: `gumroad-publish.md`.
