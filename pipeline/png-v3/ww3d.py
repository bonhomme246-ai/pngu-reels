import sys, os, json, subprocess, shutil, time
sys.path.insert(0,"/home/claude/png-v3")
from ww3d_page import html
from playwright.sync_api import sync_playwright
ARGS=["--use-gl=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist","--allow-file-access-from-files","--enable-webgl","--use-angle=swiftshader"]
def open_page(pw,scenes,pal=None):
    open("/home/claude/png-v3/ww3d.html","w").write(html())
    b=pw.chromium.launch(args=ARGS); pg=b.new_page(viewport={"width":1080,"height":1920})
    if pal: pg.add_init_script("window.PAL="+json.dumps(pal))
    msgs=[]; pg.on("console",lambda m:msgs.append(m.text)); pg.on("pageerror",lambda e:msgs.append("ERR "+str(e)))
    pg.goto("file:///home/claude/png-v3/ww3d.html"); 
    try: pg.wait_for_function("window.READY===true",timeout=30000)
    except Exception as e: print("not ready",msgs); raise
    pg.evaluate("l=>init(l)",scenes); pg.wait_for_timeout(300)
    return b,pg,msgs
if __name__=="__main__":
    d=json.load(open("/tmp/ww/plan.json")); times=[float(x) for x in sys.argv[1:]]
    os.makedirs("/tmp/ww3d",exist_ok=True)
    with sync_playwright() as pw:
        b,pg,msgs=open_page(pw,d["scenes"])
        for tt in times:
            t0=time.time(); pg.evaluate("t=>setT(t)",tt); pg.screenshot(path=f"/tmp/ww3d/t_{tt:06.2f}.png"); print(tt,round(time.time()-t0,2),"s")
        print(msgs[:5]); b.close()
