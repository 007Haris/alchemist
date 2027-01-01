# Thumbnail recipe: the 3D product box

Approved standard. Use it for every product thumbnail unless the user asks for something else. It is built in Canva from native shapes and text, with no AI generation and no credits.

## What it must have

1. One upright 3D box, slightly tilted, with a front, a left spine and a top face. It reads as a book cover.
2. The full product title on the front, word for word, in heavy condensed capitals (Anton). 4-5 lines, each filling the width.
3. The key phrase in a highlight pill. One more line may take the accent colour.
4. A short title on the spine.
5. A picture of the topic in the lower 40% of the front: the screen, list, player or label the buyer works with, showing the problem being fixed. No unrelated metaphors.
6. The platform's logo as a thick 3D object standing at the box's lower right, or built into the box art. Never flat in a corner. Tell the user that logos are trademarks with a takedown risk.
7. A pale background in the product's hue, two soft white circles, a slightly darker floor and a soft shadow.
8. In a set, every box has the same shape but its own colours and its own picture. Make the box itself fit the topic when possible (a parcel for a marketplace product).

Any figures or bars in the picture are illustrations: no invented results, ratings or sales.

## Topic pictures that were approved

| Topic | Picture |
|---|---|
| Wasted ad spend | Table of ad sets with LEAK and KEEP verdicts |
| Bad search terms | Search bar, two terms struck out and tagged EVICTED, one tagged BUYER |
| First 5 seconds of a video ad | Player with tiles 1-5 lit, progress bar, Skip button crossed out |
| Video ads plus scripts | Phone with a playing video beside numbered script cards |
| Marketplace profit | Cardboard parcel with tape and a shipping label splitting each sale |
| Suspended business profile | Profile card with a map pin, a SUSPENDED tag, and name, address and documents marked as matching |

## Canva code (1200x1200 page, `edit-design-v2`)

Is there a finished design? Copy it and edit its thumbnail page (`listing-images.md`, "Method: copy a finished design and edit it"). Use this code for the new topic picture, or for the whole box when there is nothing to copy.

Set `P` to the page id and the colours, then add the title and the picture with `S` and `T`. Coordinates are on the front face: x 0-700, y 0-900. Title goes in y 15-545, picture in y 555-870. Keep x above 640 and y above 800 clear for the logo.

```js
const P='PAGE_ID',ops=[],f='YACgEcYqQ-A,0'; // Anton
for(const e of describe_page().elements) ops.push(remove({locator_id:e.id.includes('-')?e.id:P+'-'+e.id})); // clears the page
const W=700,H=900,C=[662,618],A=-7,t=A*Math.PI/180,co=Math.cos(t),si=Math.sin(t),D=[-112,-50];
const g=(x,y)=>{const u=x-W/2,v=y-H/2;return [C[0]+u*co-v*si,C[1]+u*si+v*co]},add=(p,d)=>[p[0]+d[0],p[1]+d[1]];
const poly=(pts,color,opacity)=>{const xs=pts.map(p=>p[0]),ys=pts.map(p=>p[1]),l=Math.min(...xs),tp=Math.min(...ys),w=Math.max(...xs)-l,h=Math.max(...ys)-tp;ops.push(add_shape({page_id:P,left:l,top:tp,width:w,height:h,view_box_width:w,view_box_height:h,path:'M '+pts.map(p=>(p[0]-l).toFixed(1)+' '+(p[1]-tp).toFixed(1)).join(' L ')+' Z',color,opacity:opacity??1}))};
const ell=(cx,cy,rx,ry,color,opacity)=>ops.push(add_shape({page_id:P,left:cx-rx,top:cy-ry,width:2*rx,height:2*ry,view_box_width:2*rx,view_box_height:2*ry,path:`M 0 ${ry} A ${rx} ${ry} 0 1 1 ${2*rx} ${ry} A ${rx} ${ry} 0 1 1 0 ${ry} Z`,color,opacity:opacity??1}));
// S = shape on the front face, T = text on the front face
const S=(x,y,w,h,o)=>{const [a,b]=g(x+w/2,y+h/2);ops.push(add_shape({page_id:P,left:a-w/2,top:b-h/2,width:w,height:h,rotation:A,...o}))};
const T=(x,y,w,text,fs,o={})=>{const h=fs*1.2,[a,b]=g(x+w/2,y+h/2);ops.push(add_text({page_id:P,left:a-w/2,top:b-h/2,width:w,text,font_size:fs,line_height:1.2,color:'#ffffff',font_ref:f,text_align:'center',rotation:A,...o}))};
// scene
ops.push(set_background({page_id:P,color:BG}));ell(760,480,640,640,'#ffffff',0.28);ell(760,480,470,470,'#ffffff',0.35);
poly([[0,960],[1200,960],[1200,1200],[0,1200]],FLOOR);for(let i=0;i<5;i++) ell(560,1085,550-i*65,66-i*9,SHADOW,0.12);
// box: spine, top, front, diagonal second tone, lit edge
const TL=g(0,0),TR=g(W,0),BL=g(0,H);
poly([TL,BL,add(BL,D),add(TL,D)],SPINE);poly([TL,TR,add(TR,D),add(TL,D)],TOP);
S(0,0,W,H,{color:FRONT});poly([g(0,0),g(W,0),g(W,180),g(0,520)],FRONT_LIGHT);poly([g(0,0),g(6,0),g(6,H),g(0,H)],EDGE,0.8);
// title: T(10,y,680,'LINE',size)   pill: S(40,130,620,146,{color:ACCENT,corner_rounding:28}) then T over it
// picture: S and T calls here
// logo: stack 9-12 dark copies offset by (2.4,1.4), then the bright copy on top, about 235px, left 935, top 880
const m=add(g(0,H/2),[D[0]/2,D[1]/2]);ops.push(add_text({page_id:P,left:m[0]-420,top:m[1]-31,width:840,text:SPINE_TITLE,font_size:52,line_height:1.2,color:'#ffffff',font_ref:f,text_align:'center',rotation:-97}));
return ops;
```

- Anton is about 0.444 em wide per character: characters x 0.444 x size must stay under 640.
- `text_align` accepts `start`, `center`, `end`, `justify`. `left` fails.
- Use flat faces with one diagonal second tone. Thin gradient strips show banding.
- Overlap warnings are expected, since shapes sit on each other. Look at the rendered image, then commit with `commit_despite_warnings`.
