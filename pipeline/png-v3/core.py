import base64, os, subprocess, shutil, json
from playwright.sync_api import sync_playwright
from PIL import Image

FD = "/home/claude/png-v3/fonts_pkg/node_modules/@fontsource"
def b64(p): return base64.b64encode(open(p, "rb").read()).decode()
FONT_CSS = f"""
@font-face{{font-family:'Fraunces';font-weight:700;font-style:normal;src:url(data:font/woff2;base64,{b64(FD+'/fraunces/files/fraunces-latin-700-normal.woff2')}) format('woff2');}}
@font-face{{font-family:'Fraunces';font-weight:700;font-style:italic;src:url(data:font/woff2;base64,{b64(FD+'/fraunces/files/fraunces-latin-700-italic.woff2')}) format('woff2');}}
@font-face{{font-family:'Lato';font-weight:400;font-style:normal;src:url(data:font/woff2;base64,{b64(FD+'/lato/files/lato-latin-400-normal.woff2')}) format('woff2');}}
@font-face{{font-family:'Lato';font-weight:700;font-style:normal;src:url(data:font/woff2;base64,{b64(FD+'/lato/files/lato-latin-700-normal.woff2')}) format('woff2');}}
"""

P = {
 "dusk": dict(bg="#2B2420", tx="#FAF3E6", ac="#F0B35A", mu="#CDBFA8"),
 "paper": dict(bg="#F4EDE0", tx="#2A211A", ac="#B5532A", mu="#6B5B4B"),
}

def base_css(p):
    return f"""{FONT_CSS}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{background:{p['bg']};}}
body{{font-family:'Lato',sans-serif;color:{p['tx']};position:relative;overflow:hidden}}
h1{{font-family:'Fraunces',serif;font-weight:700;line-height:1.04;letter-spacing:-0.01em;color:{p['tx']}}}
h1 em{{font-style:italic;color:{p['ac']}}}
.label{{font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:{p['ac']}}}
.bar{{background:{p['ac']}}}
.sub{{color:{p['mu']};line-height:1.32}}
.sub b{{color:{p['ac']};font-weight:700}}
.handle{{position:absolute;left:100px;font-weight:700;letter-spacing:.04em;color:{p['mu']};font-size:34px}}
"""

def still_html(p, label, head, sub="", size=124, big_label=False):
    c = P[p]
    lab = f'<div class="label" style="font-size:34px">{label}</div><div class="bar" style="width:120px;height:5px;margin:22px 0 46px"></div>' if label else ""
    s = f'<div class="sub" style="font-size:52px;margin-top:44px;max-width:860px">{sub}</div>' if sub else ""
    return f"""<html><head><style>{base_css(c)}
.wrap{{position:absolute;left:100px;right:100px;top:150px;bottom:150px;display:flex;flex-direction:column;justify-content:center}}
</style></head><body><div class="wrap">{lab}<h1 style="font-size:{size}px">{head}</h1>{s}</div>
<div class="handle" style="bottom:56px">@projectnevergiveup</div></body></html>"""

def render_stills(jobs, outdir):
    """jobs: list of (filename, html) rendered 1080x1080 JPEG"""
    os.makedirs(outdir, exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={"width":1080,"height":1080})
        for fn, html in jobs:
            pg.set_content(html); pg.wait_for_timeout(250)
            tmp = "/tmp/_s.png"; pg.screenshot(path=tmp)
            Image.open(tmp).convert("RGB").save(os.path.join(outdir, fn), quality=94)
        b.close()

# ---------------- Reels ----------------
def reel_html(p):
    c = P[p]
    return f"""<html><head><style>{base_css(c)}
body{{width:1080px;height:1920px}}
.s{{position:absolute;left:90px;right:90px;top:690px;opacity:0}}
.s.hasbar{{top:690px}}
.bar0{{position:absolute;left:90px;top:600px;width:60px;height:5px;background:{c['ac']}}}
.lab{{position:absolute;left:90px;top:540px;opacity:0}}
.handle{{left:90px;bottom:400px}}
</style></head><body>
<div class="bar0"></div>
<div id="scenes"></div>
<div class="handle">@projectnevergiveup</div>
<script>
let scenes=[];
function init(list){{
  const root=document.getElementById('scenes'); root.innerHTML='';
  scenes=list.map(s=>{{const d=document.createElement('div');d.className='s';d.innerHTML=s.html;
    if(s.shift) d.style.top=s.shift+'px'; root.appendChild(d);return {{el:d,a:s.a,b:s.b}};}});
}}
function setT(t){{
  scenes.forEach(s=>{{
    let o=0,y=0;
    if(t>=s.a && t<s.b){{
      const fi=Math.min(1,(t-s.a)/0.35), fo=Math.min(1,(s.b-t)/0.25);
      const e=1-Math.pow(1-fi,3);
      o=Math.min(e,fo); y=(1-e)*28;
    }}
    s.el.style.opacity=o; s.el.style.transform='translateY('+y+'px)';
  }});
}}
</script></body></html>"""

def lab(text, color_var="ac", c=None):
    return f'<div class="label" style="font-size:36px;margin-bottom:30px">{text}</div>'

def scene_lie(text, c): return f'{lab("The lie")}<h1 style="font-size:104px">“{text}”</h1>'
def scene_truth(text, c): return f'{lab("The truth")}<h1 style="font-size:96px;color:{c["ac"]}">{text}</h1>'

def render_reel(p, scenes, total, outmp4, cover_html=None, cover_path=None, fps=24):
    """scenes: list of dict(a,b,html[,shift]); renders silent mp4"""
    work = "/tmp/_reel_frames"; shutil.rmtree(work, ignore_errors=True); os.makedirs(work)
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={"width":1080,"height":1920})
        pg.set_content(reel_html(p)); pg.wait_for_timeout(300)
        pg.evaluate("l=>init(l)", scenes); pg.wait_for_timeout(200)
        n = int(total*fps)
        for i in range(n):
            pg.evaluate("t=>setT(t)", i/fps)
            pg.screenshot(path=f"{work}/f_{i:04d}.jpg", type="jpeg", quality=92)
        if cover_path:
            # cover: first scene fully shown
            pg.evaluate("t=>setT(t)", (scenes[0]['a']+scenes[0]['b'])/2)
            pg.screenshot(path=cover_path, type="jpeg", quality=95)
        b.close()
    os.makedirs(os.path.dirname(outmp4), exist_ok=True)
    subprocess.run(["ffmpeg","-y","-v","error","-framerate",str(fps),"-i",f"{work}/f_%04d.jpg",
        "-c:v","libx264","-pix_fmt","yuv420p","-crf","18","-movflags","+faststart",outmp4], check=True)
