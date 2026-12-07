import sys, os, json, subprocess, shutil
sys.path.insert(0,"/home/claude/png-v3"); sys.path.insert(0,"/home/claude/tts")
import tts as T
from ww_page import page
from playwright.sync_api import sync_playwright

SID=6   # am_michael (free local Kokoro)
S=[
 dict(text="He spent eleven years climbing one ladder.", hl=["one ladder"], sp=1.04),
 dict(text="Every rung cost him something. Sleep. Weekends. Friends who stopped calling.", hl=[], sp=1.04),
 dict(text="Everyone said, “Don’t stop now. You’re so close.”", say="Everyone said, Don't stop now. You're so close.", hl=[], sp=1.04),
 dict(text="So he climbed higher, even when his hands were shaking.", hl=["hands were shaking"], sp=1.0),
 dict(text="Then he reached the top, and looked over the wall.", hl=[], sp=1.0, pause=0.9),
 dict(text="It was the wrong wall.", hl=["wrong wall"], sp=0.9, pause=1.2),
 dict(text="He thought those eleven years were wasted.", hl=[], sp=0.98, pause=0.6),
 dict(text="But look at him. He’s strong now. He can climb anything.", say="But look at him. He's strong now. He can climb anything.", hl=["strong now"], sp=1.0, pause=0.4),
 dict(text="Changing direction isn’t giving up. It’s taking everything you’ve built, somewhere better.", say="Changing direction isn't giving up. It's taking everything you've built, somewhere better.", hl=["somewhere better"], sp=1.0),
 dict(text="Never give up on you, even if you’re on the wrong wall.", say="Never give up on you, even if you're on the wrong wall.", hl=["wrong wall"], sp=0.95, last=True),
]
LEAD, TAIL, LASTTAIL = 0.35, 0.3, 2.0

def chars(text, hl):
    mark=[False]*len(text)
    for h in hl:
        i=text.find(h)
        if i>=0:
            for j in range(i,i+len(h)): mark[j]=True
    words=[]; cur=[]
    for i,ch in enumerate(text):
        if ch==" ":
            if cur: words.append(cur); cur=[]
        else: cur.append(dict(c=ch,h=mark[i]))
    if cur: words.append(cur)
    return words

def idx_of(text, frag):
    # index in the space-stripped char stream (matches JS idx counting)
    pos=text.find(frag); return len(text[:pos].replace(" ",""))

def build(outdir="/tmp/ww"):
    os.makedirs(outdir, exist_ok=True)
    t=0.0; scenes=[]; clips=[]
    for i,s in enumerate(S):
        wav=f"{outdir}/v{i+1}.wav"
        d=T.speak(s.get("say",s["text"]), wav, sid=SID, speed=s["sp"])
        tail = LASTTAIL if s.get("last") else TAIL
        dur = LEAD + d + tail + s.get("pause",0)
        text=s["text"]; n=len(text.replace(" ",""))
        fs = 62 if len(text)<=50 else (58 if len(text)<=70 else 54)
        sc=dict(id=i+1,a=round(t,3),b=round(t+dur,3),ta=round(t+LEAD,3),td=round(d*0.9,3),
                words=chars(text,s["hl"]),fs=fs)
        if i==1: sc["chipIdx"]=[idx_of(text,"Sleep."),idx_of(text,"Weekends."),idx_of(text,"Friends")]
        if i==2: sc["bubIdx"]=[idx_of(text,"Don’t"),idx_of(text,"You’re")]
        scenes.append(sc); clips.append((wav,t+LEAD)); t+=dur
    total=round(t,2)
    json.dump(dict(scenes=scenes,total=total,clips=clips),open(f"{outdir}/plan.json","w"))
    return scenes,clips,total

def frames(scenes,total,times=None,outdir="/tmp/ww",fps=24):
    wd=f"{outdir}/frames"; shutil.rmtree(wd,ignore_errors=True); os.makedirs(wd)
    with sync_playwright() as pw:
        b=pw.chromium.launch(); pg=b.new_page(viewport={"width":1080,"height":1920})
        pg.set_content(page()); pg.wait_for_timeout(400)
        pg.evaluate("l=>init(l)",scenes); pg.wait_for_timeout(200)
        if times:
            for tt in times:
                pg.evaluate("t=>setT(t)",tt); pg.screenshot(path=f"{wd}/t_{tt:06.2f}.png")
        else:
            n=int(total*fps)
            for i in range(n):
                pg.evaluate("t=>setT(t)",i/fps); pg.screenshot(path=f"{wd}/f_{i:04d}.jpg",type="jpeg",quality=92)
        b.close()

def mux(clips,total,out,outdir="/tmp/ww",fps=24):
    silent=f"{outdir}/silent.mp4"
    subprocess.run(["ffmpeg","-y","-v","error","-framerate",str(fps),"-i",f"{outdir}/frames/f_%04d.jpg","-c:v","libx264","-pix_fmt","yuv420p","-crf","18","-movflags","+faststart",silent],check=True)
    # quiet drone pad (generated, royalty-free)
    pad=f"{outdir}/pad.wav"; tt=total+1
    subprocess.run(["ffmpeg","-y","-v","error"]+sum([["-f","lavfi","-t",str(tt),"-i",f"sine=frequency={f}:sample_rate=44100"] for f in (110,164.81,220,261.63)],[])+
      ["-filter_complex","[0:a]volume=0.5[a0];[1:a]volume=0.35[a1];[2:a]volume=0.3[a2];[3:a]volume=0.18[a3];[a0][a1][a2][a3]amix=inputs=4:normalize=0,tremolo=f=0.12:d=0.35,lowpass=f=700,afade=t=in:d=2,afade=t=out:st="+str(max(0,total-2.5))+":d=2.5[p]","-map","[p]",pad],check=True)
    cmd=["ffmpeg","-y","-v","error","-i",silent,"-i",pad]
    for w,_ in clips: cmd+=["-i",w]
    fc=""
    for i,(w,st) in enumerate(clips):
        ms=int(st*1000); fc+=f"[{i+2}:a]adelay={ms}|{ms}[v{i}];"
    fc+="".join(f"[v{i}]" for i in range(len(clips)))+f"amix=inputs={len(clips)}:normalize=0[vo];"
    fc+="[1:a]volume=0.07[pd];[vo][pd]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=7[aout]"
    cmd+=["-filter_complex",fc,"-map","0:v","-map","[aout]","-c:v","copy","-c:a","aac","-b:a","160k","-t",str(total),"-movflags","+faststart",out]
    subprocess.run(cmd,check=True)

if __name__=="__main__":
    mode=sys.argv[1]
    if mode=="plan":
        sc,cl,tot=build(); print(tot); [print(s["id"],s["a"],s["b"]) for s in sc]
    elif mode=="test":
        d=json.load(open("/tmp/ww/plan.json")); times=[float(x) for x in sys.argv[2:]]
        frames(d["scenes"],d["total"],times=times)
    elif mode=="full":
        d=json.load(open("/tmp/ww/plan.json"))
        frames(d["scenes"],d["total"]); mux([tuple(c) for c in d["clips"]],d["total"],sys.argv[2])
