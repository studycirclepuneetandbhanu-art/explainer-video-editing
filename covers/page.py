"""Build the copy-paste page for published Instagram reels.

Instagram's API cannot change the caption or cover of a reel that is already
posted, so this page gives each new caption (with a Copy button) and cover.
Reads covers/reels.json, writes covers/page.html. Images load from covers/out.
"""
import json
from html import escape as e
from pathlib import Path

H = Path(__file__).parent
D = json.loads((H / "reels.json").read_text())
GROUPS = [(1, "Do these 12 first", "Your three best reels, plus the ones with an empty or copied caption."),
          (2, "Then these", "Newest first. Do five or six a day if that is easier."),
          (3, "Only the cover", "These five Chemistry captions are already good.")]

def card(o):
    i, big = o["n"], f'covers/out/{o["key"]}.jpg'
    d = f'{int(o["date"][8:])} {"Jan" if o["date"][5:7] == "01" else "Dec"}'
    cap = (f'<pre id="c{i}">{e(o["cap"])}</pre>'
           f'<button class="copy" data-c="c{i}">Copy caption</button>') if o["cap"] else ""
    return f'''<article id="r{i}"><button class="pic" data-big="{big}" aria-label="Open cover: {e(o["name"])}"><img src="{big}" alt="" width="108" height="192" loading="lazy"></button>
<div class="b"><h3>{e(o["name"])}</h3><p class="m">{e(o["chapter"])}, posted {d}</p><p class="w">{e(o["why"])}</p></div>
<div class="c">{cap}<div class="row"><a href="{e(o["url"])}" target="_blank" rel="noopener">Open reel</a><label><input type="checkbox" data-d="{i}"> Done</label></div></div></article>'''

body = "".join(f'<section><h2>{t}</h2><p class="s">{s}</p>' + "".join(card(o) for o in D["items"] if o["g"] == g) + "</section>"
               for g, t, s in GROUPS)
n = len(D["items"])
html = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>New Instagram captions and covers</title>
<meta name="claude:search" content="New captions, hashtags and covers for {n} published Instagram reels of a CBSE Class 10 Maths and Science channel. Each reel has a caption to copy, a cover picture to save, a link to open the reel and a tick for done.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#fff,#15101f);--ink:light-dark(#17102a,#f5f2fb);--mut:light-dark(#5b5370,#b5abc9);--line:light-dark(#ddd7e8,#3a3150);--cap:light-dark(#f5f3f9,#211a30);--y:#ffd60a;--v:light-dark(#5b1a9e,#c9a2ff)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans Devanagari",sans-serif}}
main{{max-width:680px;margin:auto;padding:24px 16px 64px}}h1{{font-size:28px;line-height:1.2;margin:0 0 8px;text-wrap:balance}}h2{{font-size:22px;margin:40px 0 2px}}h3{{font-size:18px;line-height:1.3;margin:0}}
p{{margin:0}}.s,.m{{color:var(--mut)}}.m{{font-size:14px;margin:2px 0 8px}}ol{{padding-left:22px;margin:8px 0}}li{{margin:4px 0}}
details{{border:1px solid var(--line);border-radius:10px;padding:0 14px;margin-top:16px}}summary{{font-weight:650;min-height:48px;display:flex;align-items:center;cursor:pointer}}details p{{margin:0 0 12px}}
.bar{{position:sticky;top:env(safe-area-inset-top,0);z-index:2;background:var(--bg);border-bottom:1px solid var(--line);display:flex;justify-content:space-between;align-items:center;gap:12px;margin:16px -16px 0;padding:4px 16px}}
.bar b{{font-variant-numeric:tabular-nums}}label{{display:inline-flex;align-items:center;gap:8px;min-height:44px;cursor:pointer}}input{{width:22px;height:22px;accent-color:var(--v)}}
article{{display:grid;grid-template-columns:108px minmax(0,1fr);gap:12px 14px;padding:20px 0;border-bottom:1px solid var(--line)}}.c{{grid-column:1/-1}}
.pic{{padding:0;border:0;background:none;cursor:pointer;height:192px}}.pic img{{display:block;border-radius:8px}}
pre{{margin:0;font:inherit;font-size:15px;white-space:pre-wrap;overflow-wrap:anywhere;background:var(--cap);border-radius:10px;padding:12px 14px;max-height:190px;overflow:auto}}
.copy{{width:100%;min-height:48px;margin-top:10px;border:0;border-radius:10px;background:var(--y);color:#17102a;font:650 16px system-ui,sans-serif;cursor:pointer}}
.row{{display:flex;justify-content:space-between;align-items:center;margin-top:4px}}a{{color:var(--v);font-weight:600;min-height:44px;display:inline-flex;align-items:center}}
:focus-visible{{outline:3px solid var(--v);outline-offset:2px}}.done .b,.done .pic{{opacity:.5}}.hide .done{{display:none}}.done pre,.done .copy{{display:none}}
dialog{{border:0;padding:14px;border-radius:14px;background:var(--bg);color:var(--ink);max-width:min(92vw,400px)}}dialog::backdrop{{background:#000b}}dialog img{{display:block;width:auto;max-width:100%;max-height:66vh;margin:10px auto;border-radius:8px}}dialog button{{width:100%;min-height:48px;border:1px solid var(--line);border-radius:10px;background:none;color:inherit;font:inherit}}
</style></head><body><main id="m">
<h1>New Instagram captions and covers</h1>
<p>Instagram only lets you change these in its own app, so each reel needs about a minute from you.</p>
<details><summary>How to change one reel</summary><ol>
<li>Tap the cover picture here. Press and hold it, then save it to your phone.</li>
<li>Tap <b>Copy caption</b>, then <b>Open reel</b>.</li>
<li>In Instagram, tap the three dots on your reel, then <b>Edit</b>.</li>
<li>Delete the old caption and paste the new one.</li>
<li>Tap <b>Cover</b> (or <b>Edit cover</b>) and choose the saved picture from your phone.</li>
<li>Save, come back here and tick <b>Done</b>.</li></ol>
<p>If your app does not show a cover option for an old reel, change only the caption.</p></details>
<div class="bar"><span><b id="k">0</b> of {n} done</span><label><input type="checkbox" id="h"> Hide done</label></div>
{body}
<section><h2>One reel I could not write</h2><p>The reel from 30 Dec that says “Scroll Mat Karo, Score Karo” has the same copied caption. I could not tell which topic it teaches.</p><a href="{e(D["unknown"])}" target="_blank" rel="noopener">Open that reel</a></section>
</main>
<dialog id="g" aria-label="Cover picture"><p>Press and hold the picture to save it.</p><img id="gi" alt="Cover picture"><button id="gx">Close</button></dialog>
<script>{{
const $=s=>document.querySelector(s),K='ig-done';let S=new Set;
try{{S=new Set(JSON.parse(localStorage.getItem(K)||'[]'))}}catch{{}}
const show=()=>{{document.querySelectorAll('[data-d]').forEach(c=>{{c.checked=S.has(c.dataset.d);c.closest('article').classList.toggle('done',c.checked)}});$('#k').textContent=S.size}};
document.addEventListener('change',v=>{{const t=v.target;if(t.id==='h')$('#m').classList.toggle('hide',t.checked);if(t.dataset.d){{t.checked?S.add(t.dataset.d):S.delete(t.dataset.d);try{{localStorage.setItem(K,JSON.stringify([...S]))}}catch{{}}show()}}}});
document.addEventListener('click',async v=>{{const p=v.target.closest('.pic'),c=v.target.closest('.copy');
if(p){{$('#gi').src=p.dataset.big;$('#g').showModal()}}
if(v.target.id==='gx'||v.target.id==='g')$('#g').close();
if(c){{const x=document.getElementById(c.dataset.c);let m='Copied';try{{await navigator.clipboard.writeText(x.textContent)}}catch{{const r=document.createRange();r.selectNodeContents(x);const s=getSelection();s.removeAllRanges();s.addRange(r);m='Text selected. Now tap Copy'}}c.textContent=m;setTimeout(()=>c.textContent='Copy caption',2500)}}}});
show()
}}</script></body></html>'''
(H / "page.html").write_text(html)
print(n, len(html))
