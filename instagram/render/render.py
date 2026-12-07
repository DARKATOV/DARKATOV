#!/usr/bin/env python3
"""Genera las diapositivas 1080x1350 de un post desde un JSON.
Uso: python3 render.py posts/2026-12-09-xxx.json  ->  posts/2026-12-09-xxx/slide-01.png ...
Diseño = atoperez.dev (tinta #0e0e10, rojo #d7141f, Montserrat + Inter)."""
import json, sys, html, pathlib
from playwright.sync_api import sync_playwright

CSS = """
:root{--ink:#0e0e10;--ink-2:#1b1b1e;--red:#d7141f;--muted:#9a9aa3}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;background:var(--ink);color:#fff;font:34px/1.45 Inter,system-ui,sans-serif;position:relative;overflow:hidden}
.grid{position:absolute;inset:0;background-image:linear-gradient(var(--ink-2) 2px,transparent 2px),linear-gradient(90deg,var(--ink-2) 2px,transparent 2px);background-size:90px 90px;opacity:.7}
.box{position:relative;height:100%;padding:100px 90px 200px;display:flex;flex-direction:column;justify-content:center}
.eyebrow{font:600 26px/1.4 Inter,sans-serif;letter-spacing:.32em;text-transform:uppercase;color:var(--red)}
h1{font:800 104px/1.05 Montserrat,system-ui,sans-serif;margin:34px 0 0}
h2{font:800 76px/1.1 Montserrat,system-ui,sans-serif;margin:30px 0 50px}
h1 .g,h2 .g{color:var(--muted)}
p,li{color:#e6e6ea;font-size:46px;line-height:1.4}li{margin:0 0 34px 50px}li::marker{color:var(--red)}
.sub{color:var(--muted);font-size:38px;margin-top:40px}
.src{margin-top:40px;color:var(--muted);font-size:26px}
.foot{position:absolute;left:90px;right:90px;bottom:70px;display:flex;align-items:center;justify-content:space-between;color:var(--muted);font:500 24px Inter}
.foot img{width:64px;height:64px;border-radius:50%;box-shadow:0 0 0 2px #fff;margin-right:18px}
.foot b{font:800 24px Montserrat;letter-spacing:.14em;color:#fff}
.bar{position:absolute;top:0;left:0;height:8px;background:var(--red)}
.body{display:flex;flex-direction:column}
code{font:600 .9em ui-monospace,monospace;background:var(--ink-2);padding:2px 10px;border-radius:8px;color:#fff}
"""
def e(s): return html.escape(s).replace("**","")
def slide(post, s, i, n, logo):
    kind = s.get("type","body")
    inner = ""
    if kind=="cover":
        inner = f'<div class="eyebrow">{e(post["pilar"])}</div><h1>{e(s["title"])}<span class="g"> {e(s.get("grey",""))}</span></h1><div class="sub">{e(s.get("sub",""))}</div>'
    elif kind=="cta":
        inner = f'<div class="eyebrow">Ato Labs</div><h1>{e(s["title"])}</h1><div class="sub">{e(s.get("sub",""))}</div>'
    else:
        pts = "".join(f"<li>{e(x)}</li>" for x in s.get("points",[]))
        txt = f"<p>{e(s['text'])}</p>" if s.get("text") else ""
        src = f'<div class="src">Fuente: {e(s["source"])}</div>' if s.get("source") else ""
        inner = f'<div class="eyebrow">{i:02d} / {n:02d}</div><h2>{e(s["title"])}</h2><div class="body">{txt}<ul>{pts}</ul>{src}</div>'
    w = int(1080*i/n)
    return f'<html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Montserrat:wght@800&display=swap" rel="stylesheet"><style>{CSS}</style></head><body><div class="grid"></div><div class="bar" style="width:{w}px"></div><div class="box">{inner}</div><div class="foot"><span style="display:flex;align-items:center"><img src="{logo}"><b>ATO LABS</b></span><span>@ato_labs · atolabsofficial.com</span></div></body></html>'

def main(path):
    p = pathlib.Path(path); post = json.loads(p.read_text())
    out = p.with_suffix(""); out.mkdir(exist_ok=True)
    import base64; logo = "data:image/png;base64,"+base64.b64encode((pathlib.Path(__file__).parent/"logo.png").read_bytes()).decode()
    slides = post["slides"]
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=__import__("os").environ.get("CHROMIUM_PATH") or None, args=["--no-sandbox"]); pg = b.new_page(viewport={"width":1080,"height":1350})
        for i,s in enumerate(slides,1):
            pg.set_content(slide(post,s,i,len(slides),logo)); pg.wait_for_timeout(600)
            pg.screenshot(path=str(out/f"slide-{i:02d}.png"))
        b.close()
    (out/"caption.txt").write_text(post["caption"]+"\n\n"+post["hashtags"]+"\n")
    print("OK", out)
if __name__=="__main__": main(sys.argv[1])
