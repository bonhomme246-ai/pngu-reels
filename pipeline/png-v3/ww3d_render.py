import sys, os, json, subprocess, shutil
sys.path.insert(0,"/home/claude/png-v3")
from ww3d import open_page
from playwright.sync_api import sync_playwright
FPS=24
def render(segments, out, work="/tmp/ww3d/r", pal=None):
    d=json.load(open("/tmp/ww/plan.json")); sc=d["scenes"]; clips=d["clips"]
    shutil.rmtree(work,ignore_errors=True); os.makedirs(work)
    times=[]; offs=[]; o=0.0
    for a,b in segments:
        offs.append((a,b,o)); n=int((b-a)*FPS)
        times+= [a+i/FPS for i in range(n)]; o+=n/FPS
    total=len(times)/FPS
    with sync_playwright() as pw:
        b,pg,msgs=open_page(pw,sc,pal)
        for i,t in enumerate(times):
            pg.evaluate("t=>setT(t)",t); pg.screenshot(path=f"{work}/f_{i:05d}.jpg",type="jpeg",quality=92)
        b.close()
    silent=f"{work}/silent.mp4"
    subprocess.run(["ffmpeg","-y","-v","error","-framerate",str(FPS),"-i",f"{work}/f_%05d.jpg","-c:v","libx264","-pix_fmt","yuv420p","-crf","18","-movflags","+faststart",silent],check=True)
    # audio: place each clip that starts inside a segment
    ins=[];fc=""
    cmd=["ffmpeg","-y","-v","error","-i",silent]
    k=0
    for w,st in clips:
        for a,bb,o in offs:
            if a<=st<bb:
                cmd+=["-i",w]; ms=int((o+st-a)*1000); fc+=f"[{k+1}:a]adelay={ms}|{ms}[v{k}];"; k+=1
    # quiet pad
    tt=total+1
    cmd+=["-f","lavfi","-t",str(tt),"-i","sine=frequency=110:sample_rate=44100","-f","lavfi","-t",str(tt),"-i","sine=frequency=164.81:sample_rate=44100","-f","lavfi","-t",str(tt),"-i","sine=frequency=220:sample_rate=44100"]
    fc+="".join(f"[v{i}]" for i in range(k))+f"amix=inputs={k}:normalize=0[vo];"
    fc+=f"[{k+1}:a]volume=0.5[p0];[{k+2}:a]volume=0.35[p1];[{k+3}:a]volume=0.3[p2];[p0][p1][p2]amix=inputs=3:normalize=0,tremolo=f=0.12:d=0.35,lowpass=f=700,afade=t=in:d=1.5,afade=t=out:st={max(0,total-2)}:d=2,volume=0.07[pd];"
    fc+="[vo][pd]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=7[aout]"
    cmd+=["-filter_complex",fc,"-map","0:v","-map","[aout]","-c:v","copy","-c:a","aac","-b:a","160k","-t",str(total),"-movflags","+faststart",out]
    subprocess.run(cmd,check=True); return total
if __name__=="__main__":
    from pals import PALS
    segs=json.loads(sys.argv[2]); print(render(segs,sys.argv[1],pal=PALS[sys.argv[3]] if len(sys.argv)>3 else None))
