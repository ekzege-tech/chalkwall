// Capture v2 screenshots of the LIVE realm (headless Chrome via CDP). Usage: node capture_v2.mjs <outdir>
import { launch } from "./cdp.mjs";
import fs from "node:fs";
const out = process.argv[2]; fs.mkdirSync(out, { recursive: true });
const R = "https://onyx.testnets.gno.land/r/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/";
const V2 = R + "chalkwall/v2";
const b = await launch();
const fill = (idx, vals) => b.ev(`(() => { const ins=[...document.querySelectorAll('input[data-action-function-param-value]')]; const vals=${JSON.stringify(vals)};
  const set=Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set;
  vals.forEach((v,i)=>{ const el=ins[${idx}+i]; if(!el) return; set.call(el,v); el.dispatchEvent(new Event('input',{bubbles:true})); el.dispatchEvent(new Event('change',{bubbles:true})); }); return ins.length; })()`);
const scrollY = y => b.ev("window.scrollTo(0," + y + ")");

// 1. wall render + full page (for panning)
await b.goto(V2, 4000);
await b.shot(out + "/wall_full.png", true);
await b.shot(out + "/wall_top.png");
{ // zoomed crop of the rendered wall (the realm's SVG image)
  const r = JSON.parse(await b.ev(`(()=>{const im=[...document.querySelectorAll('main img, article img')].sort((a,b)=>b.width-a.width)[0]; const q=im.getBoundingClientRect(); return JSON.stringify({x:q.x,y:q.y+scrollY,w:q.width,h:q.height})})()`));
  const res = await b.send("Page.captureScreenshot", { format: "png", captureBeyondViewport: true, clip: { x: r.x, y: r.y, width: r.w, height: r.h, scale: 1000 / r.w } });
  (await import("node:fs")).writeFileSync(out + "/wall_zoom.png", Buffer.from(res.data, "base64"));
}

// 2. tile editor (C2 holds the mug)
await b.goto(V2 + ":tile/1/1", 3500);
await b.shot(out + "/tile_b2_full.png", true);
await b.goto(V2 + ":tile/2/1", 3500);
await b.shot(out + "/tile_c2_full.png", true);

// 3. gno-form painting, typed step by step (Paint = inputs 0-2)
const forms = [
  ["paint", 0, ["30","31","4"], 1440],
  ["stroke", 3, ["10,10,2;11,10,2;12,10,4"], 1900],
  ["line", 4, ["8","50","40","50","6"], 2060],
  ["rect", 9, ["44","44","56","56","3"], 2500],
];
await b.goto(V2, 4000);
for (const [name, idx, vals, y] of forms) {
  await scrollY(y); await b.sleep(400);
  const steps = [[]]; vals.forEach((_, i) => steps.push(vals.slice(0, i + 1)));
  let n = 0;
  for (const s of steps) { await fill(idx, s.length ? s : vals.map(() => "")); await b.sleep(250); await b.shot(out + "/form_" + name + "_" + (n++) + ".png"); }
}

// 4. season NFT gallery, chalkbot, leaderboard
await b.goto(V2 + ":gallery", 3000); await b.shot(out + "/gallery.png");
await b.goto(R + "chalkbot/v1", 3500); await b.shot(out + "/chalkbot_full.png", true);
await b.goto(V2 + ":leaderboard", 3000); await b.shot(out + "/leaderboard.png");
await b.goto(V2 + ":painter/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d", 3000); await b.shot(out + "/painter.png");
b.close();
console.log("done");
