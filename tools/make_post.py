#!/usr/bin/env python3
"""Build one Corect post (two images + caption) from specs/<id>.json.

Usage: python3 tools/make_post.py 002
Needs google-chrome (headless). Writes posts/<id>/1.jpg, 2.jpg, caption.txt.
"""
import json
import os
import subprocess
import sys
import tempfile

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")

CSS = """
@font-face{font-family:V;src:url(Vazirmatn-Black.woff2);font-weight:900}
@font-face{font-family:V;src:url(Vazirmatn-ExtraBold.woff2);font-weight:800}
@font-face{font-family:V;src:url(Vazirmatn-Medium.woff2);font-weight:500}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden}
.slide{position:relative;width:1080px;height:1350px;overflow:hidden;direction:rtl;font-family:V,sans-serif}
.noise{position:absolute;inset:0;opacity:.09;mix-blend-mode:multiply;z-index:20;pointer-events:none;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .9 0'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>")}
.brand{position:absolute;top:64px;left:64px;display:flex;align-items:center;gap:16px;direction:ltr;z-index:5}
.brand img{width:84px;height:84px;border-radius:50%;box-shadow:0 8px 24px rgba(0,0,0,.25)}
.brand span{font-weight:900;font-size:44px}
h1{position:absolute;right:70px;top:{{TOP}}px;width:940px;font-weight:900;font-size:{{FS}}px;line-height:1.22;text-align:right}
h1 em{font-style:normal;color:#F26A1B}
"""

LIGHT = """<!doctype html><html><head><meta charset="utf-8"><style>
{{CSS}}
.slide{background:radial-gradient(circle at 15% 10%,#FFF8EE 0%,#F8EBD8 70%,#F2E0C8 100%);color:#1b1511}
.brand span{color:#1b1511}
.qc{position:absolute;left:-250px;bottom:-290px;width:900px;height:900px;border-radius:50%;background:linear-gradient(145deg,#FF8A3D,#EE5F0F)}
.qc2{position:absolute;left:-90px;bottom:-130px;width:560px;height:560px;border-radius:50%;border:3px solid rgba(255,255,255,.35)}
.clock{position:absolute;left:290px;top:520px}
.card{position:absolute;border-radius:36px;box-shadow:0 30px 60px rgba(60,30,5,.22),0 6px 14px rgba(60,30,5,.12)}
.c1{right:70px;top:715px;width:640px;background:#fff;padding:34px 38px;transform:rotate(2.2deg)}
.who{display:flex;align-items:center;gap:14px;font-weight:800;font-size:28px;margin-bottom:14px}
.c1 .who{color:#8a7a6a}
.av{width:52px;height:52px;border-radius:50%;background:linear-gradient(145deg,#d9c8b3,#b9a58e)}
.m{font-weight:800;font-size:44px;line-height:1.5}
.c1 .m{color:#1b1511}
.tag{position:absolute;right:56px;top:-26px;background:#1b1511;color:#fff;border-radius:40px;padding:8px 26px;font-weight:800;font-size:27px;box-shadow:0 8px 18px rgba(0,0,0,.25)}
.c2{left:60px;top:925px;width:700px;background:linear-gradient(145deg,#2a2018,#15100c);padding:30px 40px;transform:rotate(-2.2deg)}
.c2 .who{color:#ffb27a}
.c2 .m{color:#fff;font-size:42px}
.ok{position:absolute;left:-26px;top:-26px;width:76px;height:76px;border-radius:50%;background:#F26A1B;box-shadow:0 10px 22px rgba(242,106,27,.5);display:flex;align-items:center;justify-content:center}
.sub{position:absolute;right:70px;bottom:56px;width:520px;font-weight:800;font-size:34px;line-height:1.55;text-align:right;color:#1b1511}
.nxt{position:absolute;left:70px;bottom:70px}
</style></head><body><div class="slide">
<div class="qc"></div><div class="qc2"></div>
<div class="brand"><img src="logo.png"><span>کارکت</span></div>
<h1>{{H1}}</h1>
<div class="card c1"><div class="tag">{{TAG}}</div><div class="who"><span class="av"></span>{{WHO1}}</div><div class="m">{{MSG1}}</div></div>
<div class="card c2"><div class="ok"><svg width="40" height="40" viewBox="0 0 40 40"><path d="M9 21l8 8 15-17" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg></div><div class="who">{{WHO2}}</div><div class="m">{{MSG2}}</div></div>
<div class="sub">{{SUB}}</div>
<svg class="nxt" width="150" height="40" viewBox="0 0 150 40"><path d="M146 20H8M26 4L8 20l18 16" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div class="noise"></div>
</div></body></html>"""

DARK = """<!doctype html><html><head><meta charset="utf-8"><style>
{{CSS}}
.slide{background:radial-gradient(circle at 88% 10%,#6a3a18 0%,#25170e 45%,#0c0806 100%);color:#fff}
.dots{position:absolute;inset:0;background-image:radial-gradient(rgba(255,170,100,.22) 2px,transparent 2.5px);background-size:48px 48px;-webkit-mask-image:linear-gradient(180deg,rgba(0,0,0,.9),transparent 65%);mask-image:linear-gradient(180deg,rgba(0,0,0,.9),transparent 65%)}
.glow{position:absolute;border-radius:50%;filter:blur(70px)}
.brand span{color:#fff}
h1 em{color:#FF7A2B;text-shadow:0 0 40px rgba(255,122,43,.55)}
.chips{position:absolute;right:70px;top:640px;width:940px;display:flex;gap:14px;direction:rtl;flex-wrap:wrap}
.chip{color:#fff;border-radius:60px;padding:12px 26px;font-size:37px;font-weight:800;background:linear-gradient(180deg,rgba(255,255,255,.16),rgba(255,255,255,.06));border:2px solid rgba(255,140,70,.7);box-shadow:inset 0 1px 0 rgba(255,255,255,.25)}
.bubble{position:absolute;left:40px;top:770px}
.cta{position:absolute;right:70px;bottom:110px;width:470px;text-align:right}
.cta p{font-weight:900;font-size:60px;line-height:1.35;margin-bottom:30px}
.row{display:flex;align-items:center;gap:16px;direction:ltr;justify-content:flex-end}
.pill{background:#fff;color:#1b1511;border-radius:60px;padding:12px 40px;font-family:Arial,Helvetica,sans-serif;font-weight:900;font-size:56px;letter-spacing:.5px;box-shadow:0 14px 34px rgba(255,122,43,.35)}
.go{width:92px;height:92px;border-radius:50%;background:linear-gradient(145deg,#FF8A3D,#EE5F0F);display:flex;align-items:center;justify-content:center;box-shadow:0 14px 34px rgba(238,95,15,.55)}
</style></head><body><div class="slide">
<div class="dots"></div>
<div class="glow" style="right:-140px;top:60px;width:460px;height:460px;background:rgba(255,122,43,.35)"></div>
<div class="glow" style="left:-160px;bottom:-60px;width:520px;height:520px;background:rgba(255,122,43,.28)"></div>
<div class="brand"><img src="logo.png"><span>کارکت</span></div>
<h1>{{H1}}</h1>
<div class="chips">{{CHIPS}}</div>
<svg class="bubble" width="560" height="480" viewBox="0 0 560 480">
<defs>
<linearGradient id="g" x1="0" y1="0" x2="0.4" y2="1"><stop offset="0" stop-color="#FFA463"/><stop offset=".55" stop-color="#F26A1B"/><stop offset="1" stop-color="#D84F08"/></linearGradient>
<linearGradient id="h" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<filter id="s" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="26" stdDeviation="26" flood-color="#FF6A1A" flood-opacity=".5"/></filter>
</defs>
<g transform="rotate(-7 280 210)" filter="url(#s)">
<path d="M120 40h300c58 0 100 42 100 100v110c0 58-42 100-100 100H300l-110 76 22-76h-92C60 350 20 308 20 250V140C20 82 62 40 120 40z" fill="url(#g)"/>
<path d="M120 52h300c50 0 88 34 94 80-60-28-140-34-214-30-120 6-200 30-272 78V140c0-48 40-88 92-88z" fill="url(#h)"/>
<circle cx="170" cy="195" r="34" fill="#fff"/><circle cx="270" cy="195" r="34" fill="#fff"/><circle cx="370" cy="195" r="34" fill="#fff"/>
</g>
<g transform="rotate(8 480 70)"><rect x="430" y="10" width="110" height="80" rx="30" fill="#1b1511" stroke="#FF7A2B" stroke-width="5"/><path d="M455 62l14 14 28-30" fill="none" stroke="#FF7A2B" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></g>
</svg>
<div class="cta"><p>{{CTA}}</p><div class="row"><span class="go"><svg width="44" height="44" viewBox="0 0 44 44"><path d="M12 32L32 12M16 12h16v16" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg></span><span class="pill">corect.ir</span></div></div>
<div class="noise" style="mix-blend-mode:overlay;opacity:.12"></div>
</div></body></html>"""


def fill(template, values):
    out = template.replace("{{CSS}}", CSS)
    for key, val in values.items():
        out = out.replace("{{" + key + "}}", val)
    return out


def render(html, png_path, workdir):
    page = os.path.join(workdir, "page.html")
    with open(page, "w", encoding="utf-8") as f:
        f.write(html)
    subprocess.run(
        ["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
         "--force-device-scale-factor=1", "--window-size=1080,1350",
         f"--screenshot={png_path}", f"file://{page}"],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )


def main():
    post_id = sys.argv[1]
    with open(os.path.join(ROOT, "specs", f"{post_id}.json"), encoding="utf-8") as f:
        spec = json.load(f)
    out_dir = os.path.join(ROOT, "posts", post_id)
    os.makedirs(out_dir, exist_ok=True)

    with tempfile.TemporaryDirectory() as work:
        for name in os.listdir(ASSETS):
            os.symlink(os.path.join(ASSETS, name), os.path.join(work, name))

        a, b = spec["a"], spec["b"]
        light = fill(LIGHT, {
            "TOP": str(a.get("top", 180)), "FS": str(a.get("fs", 118)),
            "H1": "<br>".join(a["h1"]), "TAG": a["tag"], "WHO1": a["who1"], "MSG1": a["msg1"],
            "WHO2": a["who2"], "MSG2": a["msg2"], "SUB": "کارکت؛ دستیار هوشمند<br>دایرکت اینستاگرام",
        })
        chips = "".join(f'<span class="chip">{c}</span>' for c in b["chips"])
        dark = fill(DARK, {
            "TOP": str(b.get("top", 190)), "FS": str(b.get("fs", 140)),
            "H1": "<br>".join(b["h1"]), "CHIPS": chips, "CTA": "همین الان<br>امتحان کن",
        })
        for n, html in ((1, light), (2, dark)):
            png = os.path.join(work, f"{n}.png")
            render(html, png, work)
            Image.open(png).convert("RGB").save(os.path.join(out_dir, f"{n}.jpg"), quality=92)

    with open(os.path.join(out_dir, "caption.txt"), "w", encoding="utf-8") as f:
        f.write(spec["caption"].strip() + "\n")
    print("built", out_dir)


if __name__ == "__main__":
    main()
