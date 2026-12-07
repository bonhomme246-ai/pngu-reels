"""Generic runner for a 3D story: open_page / render, for any page module that exposes html()."""
import sys, os, json, subprocess, shutil, time, importlib
sys.path.insert(0,"/home/claude/png-v3")
from playwright.sync_api import sync_playwright
ARGS=["--use-gl=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist","--allow-file-access-from-files","--enable-webgl","--use-angle=swiftshader"]
FPS=24

def open_page(pw,page_module,scenes,pal=None):
    mod=importlib.import_module(page_module)
    path=f"/home/claude/png-v3/{page_module}.html"
    open(path,"w").write(mod.html())
    b=pw.chromium.launch(args=ARGS); pg=b.new_page(viewport={"width":1080,"height":1920})
    if pal: pg.add_init_script("window.PAL="+json.dumps(pal))
    msgs=[]; pg.on("console",lambda m:msgs.append(m.text)); pg.on("pageerror",lambda e:msgs.append("ERR "+str(e)))
    pg.goto("file://"+path)
    try: pg.wait_for_function("window.READY===true",timeout=30000)
    except Exception: print("not ready",msgs); raise
    pg.evaluate("l=>init(l)",scenes); pg.wait_for_timeout(300)
    return b,pg,msgs

def test_frames(page_module,plan,times,pal=None,outdir="/tmp/story_test"):
    d=json.load(open(plan)); os.makedirs(outdir,exist_ok=True)
    with sync_playwright() as pw:
        b,pg,msgs=open_page(pw,page_module,d["scenes"],pal)
        for tt in times:
            t0=time.time(); pg.evaluate("t=>setT(t)",tt); pg.screenshot(path=f"{outdir}/t_{tt:06.2f}.png"); print(tt,round(time.time()-t0,2),"s")
        print([m for m in msgs if "ERR" in m or "rror" in m][:5]); b.close()

def render(page_module,plan,out,work,pal=None,segments=None,pad_hz=(110,164.81,220),reuse=False):
    d=json.load(open(plan)); sc=d["scenes"]; clips=d["clips"]
    segments=segments or [[0,d["total"]]]
    reuse = reuse and os.path.exists(f"{work}/silent.mp4")
    if not reuse:
        shutil.rmtree(work,ignore_errors=True); os.makedirs(work)
    times=[]; offs=[]; o=0.0
    for a,b_ in segments:
        offs.append((a,b_,o)); n=int((b_-a)*FPS)
        times+= [a+i/FPS for i in range(n)]; o+=n/FPS
    total=len(times)/FPS
    silent=f"{work}/silent.mp4"
    if not reuse:
        with sync_playwright() as pw:
            b,pg,msgs=open_page(pw,page_module,sc,pal)
            for i,t in enumerate(times):
                pg.evaluate("t=>setT(t)",t); pg.screenshot(path=f"{work}/f_{i:05d}.jpg",type="jpeg",quality=92)
            b.close()
        subprocess.run(["ffmpeg","-y","-v","error","-framerate",str(FPS),"-i",f"{work}/f_%05d.jpg","-c:v","libx264","-pix_fmt","yuv420p","-crf","18","-movflags","+faststart",silent],check=True)
    cmd=["ffmpeg","-y","-v","error","-i",silent]; fc=""; k=0
    for w,st in clips:
        for a,bb,o in offs:
            if a<=st<bb:
                cmd+=["-i",w]; ms=int((o+st-a)*1000); fc+=f"[{k+1}:a]adelay={ms}|{ms}[v{k}];"; k+=1
    tt=total+1
    for f in pad_hz: cmd+=["-f","lavfi","-t",str(tt),"-i",f"sine=frequency={f}:sample_rate=44100"]
    fc+="".join(f"[v{i}]" for i in range(k))+f"amix=inputs={k}:normalize=0[vo];"
    fc+=f"[{k+1}:a]volume=0.5[p0];[{k+2}:a]volume=0.35[p1];[{k+3}:a]volume=0.3[p2];[p0][p1][p2]amix=inputs=3:normalize=0,tremolo=f=0.12:d=0.35,lowpass=f=700,afade=t=in:d=1.5,afade=t=out:st={max(0,total-2)}:d=2,volume=0.07[pd];"
    fc+="[vo][pd]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=7[aout]"
    cmd+=["-filter_complex",fc,"-map","0:v","-map","[aout]","-c:v","copy","-c:a","aac","-b:a","160k","-t",str(total),"-movflags","+faststart",out]
    subprocess.run(cmd,check=True); return total
