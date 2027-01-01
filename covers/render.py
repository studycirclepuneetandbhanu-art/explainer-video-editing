"""Renders covers/out/<key>.jpg (1080x1920). Everything important sits inside the centre 3:4 area
(y 240-1680), which is what the Instagram profile grid shows.  Run: python covers/render.py"""
import json, pathlib, subprocess, html
from data import DATA
H = pathlib.Path(__file__).parent
COL = {"Poly": ("#3a0ca3", "#7209b7"), "Line": ("#0b3bb3", "#0a7bd6"), "Quad": ("#7a0b5c", "#c2185b"), "Tria": ("#00504a", "#008f7a"),
       "Circ": ("#8a1c00", "#e0480b"), "Area": ("#8a1c00", "#d9480f"), "Trig": ("#5b0f8b", "#b5179e"), "Stat": ("#073b6b", "#0086a8"),
       "Prob": ("#9b0f2e", "#e11d48"), "Real": ("#14213d", "#3f51b5"), "Surf": ("#0b4f3f", "#12946b"), "Coor": ("#0b3bb3", "#0097a7"),
       "Biol": ("#14532d", "#1f9d4d"), "Chem": ("#4a148c", "#0277bd")}
CSS = """
@font-face{font-family:P;font-weight:700;src:url(fonts/Poppins-Bold.ttf)}@font-face{font-family:P;font-weight:800;src:url(fonts/Poppins-ExtraBold.ttf)}@font-face{font-family:P;font-weight:900;src:url(fonts/Poppins-Black.ttf)}
*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:P,'DejaVu Sans','Noto Color Emoji';color:#fff}
.ray{position:absolute;inset:-500px;background:repeating-conic-gradient(from 0deg at 50% 52%,#ffffff12 0 9deg,transparent 9deg 18deg)}
.in{position:absolute;left:60px;right:60px;top:270px;height:1380px;display:flex;flex-direction:column;align-items:center;justify-content:space-between;text-align:center}
.tag{background:#fff;color:#111;font-weight:800;font-size:44px;border-radius:60px;padding:14px 40px;white-space:nowrap}
.h{font-weight:900;line-height:1.08;letter-spacing:-3px;text-shadow:0 10px 0 #0006}.h div{white-space:nowrap;width:max-content;margin:auto}.h .b{color:#FFD60A}
.q{background:#fff;color:#0b0f18;border-radius:44px;width:960px;padding:44px 30px;font-weight:800;line-height:1.35;box-shadow:0 20px 0 #0005;transform:rotate(-1.5deg)}.q div{white-space:nowrap;width:max-content;margin:auto}
.f{display:flex;align-items:center;gap:30px;text-align:left;font-weight:800;font-size:46px;line-height:1.2}.f img{width:250px;height:250px}.f span{display:block;color:#FFD60A;font-size:40px}
"""
def page(d):
    a, b = COL[d["chapter"][:4]]
    e = html.escape
    return f"""<!doctype html><meta charset=utf8><style>{CSS}body{{background:linear-gradient(160deg,{a},{b})}}</style><div class=ray></div>
<div class=in><div class=tag>{e(d['chapter'])}</div><div class=h><div>{e(d['h1'])}</div><div class=b>{e(d['h2'])}</div></div>
<div class=q>{''.join('<div>'+e(x)+'</div>' for x in d['cq'].split('~'))}</div>
<div class=f><img src=../engine/logo.png><div>Class 10 Boards<span>Puneet &amp; Bhanu Study Circle</span></div></div></div>"""
(H / "out").mkdir(exist_ok=True)
(H / "jobs.json").write_text(json.dumps([[d["key"], page(d)] for d in DATA]))
(H / "shot.js").write_text(r"""const {chromium}=require('playwright'),fs=require('fs'),path=require('path');(async()=>{
const J=JSON.parse(fs.readFileSync(path.join(__dirname,'jobs.json'))),b=await chromium.launch();let i=0;
await Promise.all([0,1,2,3].map(async w=>{const p=await b.newPage({viewport:{width:1080,height:1920}});const tmp=path.join(__dirname,`_${w}.html`);
while(i<J.length){const [k,h]=J[i++];fs.writeFileSync(tmp,h);await p.goto('file://'+tmp);await p.evaluate(async()=>{await document.fonts.ready;
const fit=(s,max,W)=>{for(const n of document.querySelectorAll(s)){let f=max;n.style.fontSize=f+'px';while([...n.children].some(c=>c.offsetWidth>W)&&f>30)n.style.fontSize=--f+'px'}};fit('.h',215,960);fit('.q',108,880)});
await p.screenshot({path:path.join(__dirname,'out',k+'.jpg'),type:'jpeg',quality:86})}fs.unlinkSync(tmp)}));await b.close()})()""")
subprocess.run(["node", str(H / "shot.js")], check=True)
(H / "jobs.json").unlink(); (H / "shot.js").unlink()
