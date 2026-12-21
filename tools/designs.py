"""Slide layouts for Corect posts. Each style returns (slide_1_html, slide_2_html).

Same palette everywhere (cream, orange, dark brown); only the layout changes.
"""

BASE = """
@font-face{font-family:V;src:url(Vazirmatn-Black.woff2);font-weight:900}
@font-face{font-family:V;src:url(Vazirmatn-ExtraBold.woff2);font-weight:800}
@font-face{font-family:V;src:url(Vazirmatn-Medium.woff2);font-weight:500}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden}
.slide{position:relative;width:1080px;height:1350px;overflow:hidden;direction:rtl;font-family:V,sans-serif}
.noise{position:absolute;inset:0;opacity:.09;mix-blend-mode:multiply;z-index:30;pointer-events:none;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .9 0'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>")}
.brand{position:absolute;top:64px;left:64px;display:flex;align-items:center;gap:16px;direction:ltr;z-index:6}
.brand img{width:84px;height:84px;border-radius:50%;box-shadow:0 8px 24px rgba(0,0,0,.25)}
.brand span{font-weight:900;font-size:44px}
h1{position:absolute;right:70px;width:940px;font-weight:900;line-height:1.22;text-align:right;z-index:5}
h1 em{font-style:normal;color:#F26A1B}
.cream{background:radial-gradient(circle at 15% 10%,#FFF8EE 0%,#F8EBD8 70%,#F2E0C8 100%);color:#1b1511}
.cream .brand span{color:#1b1511}
.dark{background:radial-gradient(circle at 88% 10%,#6a3a18 0%,#25170e 45%,#0c0806 100%);color:#fff}
.dark .brand span{color:#fff}
.dark h1 em{color:#FF7A2B;text-shadow:0 0 40px rgba(255,122,43,.55)}
.orange{background:linear-gradient(155deg,#FF9347 0%,#F26A1B 48%,#DB520A 100%);color:#fff}
.orange .brand span{color:#fff}
.pill{display:inline-block;background:#fff;color:#1b1511;border-radius:60px;padding:12px 40px;font-family:Arial,Helvetica,sans-serif;font-weight:900;font-size:56px;letter-spacing:.5px;box-shadow:0 14px 34px rgba(0,0,0,.25)}
.go{width:92px;height:92px;border-radius:50%;background:linear-gradient(145deg,#FF8A3D,#EE5F0F);display:flex;align-items:center;justify-content:center;box-shadow:0 14px 34px rgba(238,95,15,.55)}
.cta{position:absolute;right:70px;bottom:90px;z-index:5;text-align:right}
.cta p{font-weight:900;font-size:58px;line-height:1.35;margin-bottom:26px}
.row{display:flex;align-items:center;gap:16px;direction:ltr;justify-content:flex-end}
.chk{width:62px;height:62px;border-radius:50%;background:#F26A1B;display:flex;align-items:center;justify-content:center;flex:none;box-shadow:0 8px 20px rgba(242,106,27,.45)}
"""

CHECK = '<svg width="34" height="34" viewBox="0 0 40 40"><path d="M9 21l8 8 15-17" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ARROW = '<svg width="44" height="44" viewBox="0 0 44 44"><path d="M12 32L32 12M16 12h16v16" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def wrap(css, cls, inner, noise_blend=""):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{BASE}{css}</style></head>'
            f'<body><div class="slide {cls}">{inner}<div class="noise" {noise_blend}></div></div></body></html>')


def brand():
    return '<div class="brand"><img src="logo.png"><span>کارکت</span></div>'


def h1(lines, top, fs):
    return f'<h1 style="top:{top}px;font-size:{fs}px">{"<br>".join(lines)}</h1>'


def cta(text="همین الان<br>امتحان کن"):
    return (f'<div class="cta"><p>{text}</p><div class="row"><span class="go">{ARROW}</span>'
            f'<span class="pill">corect.ir</span></div></div>')


# ---------------------------------------------------------------- chat (cards)
def chat(s):
    a, b = s["a"], s["b"]
    css = """
.qc{position:absolute;left:-250px;bottom:-290px;width:900px;height:900px;border-radius:50%;background:linear-gradient(145deg,#FF8A3D,#EE5F0F)}
.qc2{position:absolute;left:-90px;bottom:-130px;width:560px;height:560px;border-radius:50%;border:3px solid rgba(255,255,255,.35)}
.card{position:absolute;border-radius:36px;box-shadow:0 30px 60px rgba(60,30,5,.22),0 6px 14px rgba(60,30,5,.12)}
.c1{right:70px;top:715px;width:640px;background:#fff;padding:34px 38px;transform:rotate(2.2deg)}
.who{display:flex;align-items:center;gap:14px;font-weight:800;font-size:28px;margin-bottom:14px}
.c1 .who{color:#8a7a6a}.av{width:52px;height:52px;border-radius:50%;background:linear-gradient(145deg,#d9c8b3,#b9a58e)}
.m{font-weight:800;font-size:44px;line-height:1.5}
.tag{position:absolute;right:56px;top:-26px;background:#1b1511;color:#fff;border-radius:40px;padding:8px 26px;font-weight:800;font-size:27px}
.c2{left:60px;top:925px;width:700px;background:linear-gradient(145deg,#2a2018,#15100c);padding:30px 40px;transform:rotate(-2.2deg)}
.c2 .who{color:#ffb27a}.c2 .m{color:#fff;font-size:42px}
.ok{position:absolute;left:-26px;top:-26px;width:76px;height:76px;border-radius:50%;background:#F26A1B;display:flex;align-items:center;justify-content:center}
.sub{position:absolute;right:70px;bottom:56px;width:520px;font-weight:800;font-size:34px;line-height:1.55}
"""
    s1 = wrap(css, "cream",
              f'<div class="qc"></div><div class="qc2"></div>{brand()}{h1(a["h1"], 180, 118)}'
              f'<div class="card c1"><div class="tag">{a["tag"]}</div><div class="who"><span class="av"></span>{a["who1"]}</div><div class="m">{a["msg1"]}</div></div>'
              f'<div class="card c2"><div class="ok">{CHECK}</div><div class="who">{a["who2"]}</div><div class="m">{a["msg2"]}</div></div>'
              '<div class="sub">کارکت؛ دستیار هوشمند<br>دایرکت اینستاگرام</div>')
    return s1, dark_bubble(b)


def dark_bubble(b):
    chips = "".join(f'<span class="chip">{c}</span>' for c in b["chips"])
    css = """
.dots{position:absolute;inset:0;background-image:radial-gradient(rgba(255,170,100,.22) 2px,transparent 2.5px);background-size:48px 48px;-webkit-mask-image:linear-gradient(180deg,rgba(0,0,0,.9),transparent 65%);mask-image:linear-gradient(180deg,rgba(0,0,0,.9),transparent 65%)}
.glow{position:absolute;border-radius:50%;filter:blur(70px)}
.chips{position:absolute;right:70px;top:640px;width:940px;display:flex;gap:14px;flex-wrap:wrap}
.chip{color:#fff;border-radius:60px;padding:12px 26px;font-size:37px;font-weight:800;background:linear-gradient(180deg,rgba(255,255,255,.16),rgba(255,255,255,.06));border:2px solid rgba(255,140,70,.7)}
.bubble{position:absolute;left:40px;top:770px}
"""
    bubble = """<svg class="bubble" width="560" height="480" viewBox="0 0 560 480"><defs>
<linearGradient id="g" x1="0" y1="0" x2="0.4" y2="1"><stop offset="0" stop-color="#FFA463"/><stop offset=".55" stop-color="#F26A1B"/><stop offset="1" stop-color="#D84F08"/></linearGradient>
<linearGradient id="h" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<filter id="s" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="26" stdDeviation="26" flood-color="#FF6A1A" flood-opacity=".5"/></filter></defs>
<g transform="rotate(-7 280 210)" filter="url(#s)"><path d="M120 40h300c58 0 100 42 100 100v110c0 58-42 100-100 100H300l-110 76 22-76h-92C60 350 20 308 20 250V140C20 82 62 40 120 40z" fill="url(#g)"/>
<path d="M120 52h300c50 0 88 34 94 80-60-28-140-34-214-30-120 6-200 30-272 78V140c0-48 40-88 92-88z" fill="url(#h)"/>
<circle cx="170" cy="195" r="34" fill="#fff"/><circle cx="270" cy="195" r="34" fill="#fff"/><circle cx="370" cy="195" r="34" fill="#fff"/></g>
<g transform="rotate(8 480 70)"><rect x="430" y="10" width="110" height="80" rx="30" fill="#1b1511" stroke="#FF7A2B" stroke-width="5"/><path d="M455 62l14 14 28-30" fill="none" stroke="#FF7A2B" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></g></svg>"""
    inner = (f'<div class="dots"></div><div class="glow" style="right:-140px;top:60px;width:460px;height:460px;background:rgba(255,122,43,.35)"></div>'
             f'<div class="glow" style="left:-160px;bottom:-60px;width:520px;height:520px;background:rgba(255,122,43,.28)"></div>'
             f'{brand()}{h1(b["h1"], b.get("top", 190), b.get("fs", 140))}<div class="chips">{chips}</div>{bubble}{cta()}')
    return wrap(css, "dark", inner, 'style="mix-blend-mode:overlay;opacity:.12"')


# ---------------------------------------------------------------- phone
def phone(s):
    a, b = s["a"], s["b"]
    css = """
.blob{position:absolute;right:-220px;bottom:-260px;width:860px;height:860px;border-radius:50%;background:linear-gradient(145deg,#FF8A3D,#EE5F0F)}
.ring{position:absolute;right:-60px;bottom:-100px;width:540px;height:540px;border-radius:50%;border:3px solid rgba(255,255,255,.4)}
.phone{position:absolute;left:300px;top:640px;width:500px;height:860px;border-radius:76px;background:#1b1511;padding:16px;transform:rotate(-6deg);box-shadow:0 50px 90px rgba(60,30,5,.38);z-index:4}
.scr{width:100%;height:100%;border-radius:62px;background:#FFFBF5;overflow:hidden;position:relative}
.top{height:112px;background:#fff;border-bottom:2px solid #f0e4d2;display:flex;align-items:center;gap:14px;padding:0 24px;direction:rtl}
.top img{width:60px;height:60px;border-radius:50%}.top b{font-size:30px;font-weight:900}.top i{font-style:normal;font-size:22px;color:#2a9d4a;font-weight:800;display:block}
.msgs{padding:26px 22px;display:flex;flex-direction:column;gap:18px}
.b{max-width:370px;padding:18px 24px;border-radius:30px;font-weight:800;font-size:31px;line-height:1.5}
.me{align-self:flex-start;background:#EDE3D4;color:#1b1511;border-bottom-right-radius:8px}
.bot{align-self:flex-end;background:linear-gradient(145deg,#FF8A3D,#EE5F0F);color:#fff;border-bottom-left-radius:8px}
.note{position:absolute;right:70px;top:640px;z-index:5;background:#1b1511;color:#fff;border-radius:30px;padding:16px 28px;font-weight:800;font-size:30px;transform:rotate(3deg);box-shadow:0 18px 40px rgba(0,0,0,.25)}
"""
    msgs = f'<div class="b me">{a["msg1"]}</div><div class="b bot">{a["msg2"]}</div>'
    if a.get("msg3"):
        msgs += f'<div class="b me">{a["msg3"]}</div>'
    s1 = wrap(css, "cream",
              f'<div class="blob"></div><div class="ring"></div>{brand()}{h1(a["h1"], 180, 112)}'
              f'<div class="note">{a["tag"]}</div>'
              f'<div class="phone"><div class="scr"><div class="top"><img src="logo.png"><div><b>{a.get("who","کارکت")}</b><i>آنلاین</i></div></div><div class="msgs">{msgs}</div></div></div>')
    return s1, checklist(b)


def checklist(b):
    css = """
.dots{position:absolute;inset:0;background-image:radial-gradient(rgba(255,170,100,.2) 2px,transparent 2.5px);background-size:48px 48px;-webkit-mask-image:linear-gradient(180deg,rgba(0,0,0,.9),transparent 60%);mask-image:linear-gradient(180deg,rgba(0,0,0,.9),transparent 60%)}
.glow{position:absolute;border-radius:50%;filter:blur(80px)}
.list{position:absolute;right:70px;top:560px;width:940px;display:flex;flex-direction:column;gap:22px}
.it{display:flex;align-items:center;gap:26px;padding:24px 30px;border-radius:44px;background:linear-gradient(180deg,rgba(255,255,255,.14),rgba(255,255,255,.05));border:2px solid rgba(255,140,70,.55);font-weight:800;font-size:46px}
"""
    items = "".join(f'<div class="it"><span class="chk">{CHECK}</span>{p}</div>' for p in b["points"])
    inner = (f'<div class="dots"></div><div class="glow" style="right:-160px;top:20px;width:500px;height:500px;background:rgba(255,122,43,.35)"></div>'
             f'<div class="glow" style="left:-200px;bottom:-100px;width:560px;height:560px;background:rgba(255,122,43,.28)"></div>'
             f'{brand()}{h1(b["h1"], 190, b.get("fs", 128))}<div class="list">{items}</div>{cta("همین الان امتحان کن")}')
    return wrap(css, "dark", inner, 'style="mix-blend-mode:overlay;opacity:.12"')


# ---------------------------------------------------------------- steps
def steps(s):
    a, b = s["a"], s["b"]
    css = """
.cir{position:absolute;left:-200px;top:-200px;width:560px;height:560px;border-radius:50%;background:linear-gradient(145deg,#FFB27A,#F26A1B);opacity:.9}
.line{position:absolute;right:122px;top:560px;width:0;height:560px;border-right:6px dashed rgba(242,106,27,.55)}
.st{position:absolute;right:70px;width:940px;display:flex;align-items:center;gap:30px}
.num{width:110px;height:110px;border-radius:50%;background:linear-gradient(145deg,#FF8A3D,#EE5F0F);color:#fff;font-weight:900;font-size:62px;display:flex;align-items:center;justify-content:center;flex:none;box-shadow:0 14px 30px rgba(238,95,15,.45)}
.stc{flex:1;background:#fff;border-radius:40px;padding:30px 36px;font-weight:800;font-size:44px;line-height:1.45;box-shadow:0 22px 50px rgba(60,30,5,.14)}
.stc.dk{background:linear-gradient(145deg,#2a2018,#15100c);color:#fff}
"""
    nums = ["۱", "۲", "۳"]
    rows = ""
    for i, p in enumerate(a["points"]):
        rows += f'<div class="st" style="top:{520 + i * 235}px"><span class="num">{nums[i]}</span><div class="stc {"dk" if i == 2 else ""}">{p}</div></div>'
    s1 = wrap(css, "cream", f'<div class="cir"></div>{brand()}{h1(a["h1"], 190, 112)}<div class="line"></div>{rows}')
    # slide 2: full-bleed orange
    chips = "".join(f'<span class="oc">{c}</span>' for c in b["chips"])
    css2 = """
.big{position:absolute;left:-260px;bottom:-320px;width:920px;height:920px;border-radius:50%;background:rgba(255,255,255,.12)}
.big2{position:absolute;left:-120px;bottom:-180px;width:640px;height:640px;border-radius:50%;border:3px solid rgba(255,255,255,.45)}
.chips{position:absolute;right:70px;top:640px;width:940px;display:flex;gap:14px;flex-wrap:wrap}
.oc{border-radius:60px;padding:12px 30px;font-size:38px;font-weight:800;background:rgba(255,255,255,.2);border:2px solid rgba(255,255,255,.75);color:#fff}
.orange h1 em{color:#1b1511}
"""
    s2 = wrap(css2, "orange",
              f'<div class="big"></div><div class="big2"></div>{brand()}{h1(b["h1"], 190, b.get("fs", 140))}<div class="chips">{chips}</div>{cta()}',
              'style="mix-blend-mode:soft-light;opacity:.25"')
    return s1, s2


# ---------------------------------------------------------------- split
def split(s):
    a, b = s["a"], s["b"]
    css = """
.top{position:absolute;left:0;right:0;top:0;height:660px;background:linear-gradient(160deg,#2a1b11,#120b07)}
.bot{position:absolute;left:0;right:0;top:600px;bottom:0;background:linear-gradient(160deg,#FF9347,#EE5F0F);border-radius:90px 90px 0 0}
.dots{position:absolute;left:0;right:0;top:0;height:560px;background-image:radial-gradient(rgba(255,170,100,.22) 2px,transparent 2.5px);background-size:48px 48px}
.top h1{color:#fff}.top h1 em{color:#FF8A3D}
.cd{position:absolute;border-radius:38px;box-shadow:0 30px 60px rgba(60,20,0,.35)}
.k1{right:70px;top:735px;width:700px;background:#fff;padding:34px 40px;color:#1b1511;transform:rotate(1.8deg)}
.k2{left:60px;top:955px;width:740px;background:#1b1511;padding:34px 40px;color:#fff;transform:rotate(-1.8deg)}
.w{font-weight:800;font-size:28px;margin-bottom:10px;color:#9a8a7a}.k2 .w{color:#ffb27a}
.m{font-weight:900;font-size:44px;line-height:1.45}
.tg{position:absolute;right:50px;top:-24px;background:#F26A1B;color:#fff;border-radius:40px;padding:8px 26px;font-weight:800;font-size:27px}
.sub{position:absolute;right:70px;bottom:44px;width:560px;font-weight:900;font-size:34px;line-height:1.55;color:#fff}
"""
    s1 = wrap(css, "orange",
              f'<div class="top"></div><div class="dots"></div><div class="bot"></div>{brand()}'
              f'<div style="position:absolute;inset:0;z-index:5">{h1(a["h1"], 190, a.get("fs", 100))}</div>'
              f'<div class="cd k1"><div class="tg">{a["tag"]}</div><div class="w">{a["who1"]}</div><div class="m">{a["msg1"]}</div></div>'
              f'<div class="cd k2"><div class="w">{a["who2"]}</div><div class="m">{a["msg2"]}</div></div>'
              '<div class="sub">کارکت؛ دستیار هوشمند<br>دایرکت اینستاگرام</div>',
              'style="mix-blend-mode:soft-light;opacity:.3"')
    # slide 2: cream grid
    css2 = """
.blob{position:absolute;left:-180px;top:-180px;width:520px;height:520px;border-radius:50%;background:linear-gradient(145deg,#FFB27A,#F26A1B)}
.grid{position:absolute;right:70px;top:560px;width:940px;display:grid;grid-template-columns:1fr 1fr;gap:22px}
.g{background:#fff;border-radius:40px;padding:34px 30px;font-weight:900;font-size:44px;line-height:1.35;display:flex;align-items:center;gap:20px;box-shadow:0 22px 50px rgba(60,30,5,.14);min-height:150px}
.g .chk{width:56px;height:56px}
.bar{position:absolute;left:0;right:0;bottom:0;height:250px;background:#1b1511;border-radius:70px 70px 0 0;z-index:4}
.cta{bottom:60px;color:#fff}
"""
    grid = "".join(f'<div class="g"><span class="chk">{CHECK}</span>{c}</div>' for c in b["chips"])
    s2 = wrap(css2, "cream",
              f'<div class="blob"></div>{brand()}{h1(b["h1"], 190, b.get("fs", 120))}<div class="grid">{grid}</div><div class="bar"></div>'
              '<div class="cta" style="display:flex;align-items:center;gap:30px;flex-direction:row-reverse;right:70px;left:70px;justify-content:space-between;bottom:70px">'
              f'<p style="margin:0;font-size:50px;color:#fff">همین الان امتحان کن</p><div class="row"><span class="go">{ARROW}</span><span class="pill">corect.ir</span></div></div>')
    return s1, s2


# ---------------------------------------------------------------- circle
def circle(s):
    a, b = s["a"], s["b"]
    css = """
.ring{position:absolute;left:50%;top:480px;width:960px;height:960px;margin-left:-480px;border-radius:50%;border:3px solid rgba(255,255,255,.4)}
.cr{position:absolute;left:50%;top:540px;width:780px;height:780px;margin-left:-390px;border-radius:50%;background:#FFF6E9;box-shadow:0 50px 110px rgba(90,25,0,.4);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;color:#1b1511;padding:50px}
.cr .big{font-weight:900;font-size:100px;line-height:1.2}.cr .big em{font-style:normal;color:#F26A1B}
.cr .small{margin-top:20px;font-weight:800;font-size:36px;color:#6b5a4a;line-height:1.5}
.pl{position:absolute;right:70px;top:300px;display:flex;gap:12px;flex-wrap:wrap;width:940px;z-index:5}
.pl span{border-radius:50px;padding:10px 26px;font-size:36px;font-weight:800;background:rgba(255,255,255,.2);border:2px solid rgba(255,255,255,.8)}
"""
    pl = "".join(f"<span>{p}</span>" for p in a.get("pills", []))
    s1 = wrap(css, "orange",
              f'<div class="ring"></div>{brand()}{h1(a["h1"], 180, a.get("fs", 100))}'
              f'<div class="cr"><div class="big">{a["big"]}</div><div class="small">{a["small"]}</div></div>',
              'style="mix-blend-mode:soft-light;opacity:.3"')
    return s1, dark_bubble(b)


STYLES = {"chat": chat, "phone": phone, "steps": steps, "split": split, "circle": circle}
