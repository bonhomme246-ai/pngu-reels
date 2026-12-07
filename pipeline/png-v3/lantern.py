"""The Lantern: script, narration plan, CLI.  python3 lantern.py plan | test <times> | full <out.mp4>"""
import sys, os, json
sys.path.insert(0,"/home/claude/png-v3"); sys.path.insert(0,"/home/claude/tts")
import tts as T
from ww import chars
from pals import PALS

SID=6
LEAD, TAIL, LASTTAIL = 0.35, 0.3, 2.0
S=[
 dict(text="He was walking a dark road at night.", hl=["dark road"], sp=1.03),
 dict(text="His lantern lit only a few steps ahead.", hl=["few steps"], sp=1.03),
 dict(text="And that scared him.", hl=["scared"], sp=0.95, pause=0.4),
 dict(text="How do you keep going when you can’t see where it ends?", say="How do you keep going, when you can't see where it ends?", hl=["can’t see"], sp=1.0, pause=0.4),
 dict(text="So he stopped, and waited for the whole road to light up.", hl=["whole road"], sp=1.0, pause=0.5),
 dict(text="It never did.", hl=["never"], sp=0.88, pause=1.4),
 dict(text="Then he took one step. And the light moved with him.", hl=["light moved"], sp=0.98, pause=0.5),
 dict(text="Then another. And another.", hl=[], sp=0.98, pause=0.3),
 dict(text="You don’t need to see the whole road. Just the next step.", say="You don't need to see the whole road. Just the next step.", hl=["next step"], sp=0.97, pause=0.3),
 dict(text="Never give up on you.", hl=["you"], sp=0.9, last=True),
]
PLAN="/tmp/lantern/plan.json"

def build(outdir="/tmp/lantern"):
    os.makedirs(outdir,exist_ok=True)
    t=0.0; scenes=[]; clips=[]
    for i,s in enumerate(S):
        wav=f"{outdir}/v{i+1}.wav"
        d=T.speak(s.get("say",s["text"]), wav, sid=SID, speed=s["sp"])
        tail = LASTTAIL if s.get("last") else TAIL
        dur = LEAD + d + tail + s.get("pause",0)
        text=s["text"]
        fs = 62 if len(text)<=50 else (58 if len(text)<=70 else 54)
        sc=dict(id=i+1,a=round(t,3),b=round(t+dur,3),ta=round(t+LEAD,3),td=round(d*0.9,3),words=chars(text,s["hl"]),fs=fs)
        scenes.append(sc); clips.append((wav,t+LEAD)); t+=dur
    total=round(t,2)
    json.dump(dict(scenes=scenes,total=total,clips=clips),open(PLAN,"w"))
    return scenes,clips,total

if __name__=="__main__":
    import story_run as R
    mode=sys.argv[1]
    if mode=="plan":
        sc,cl,tot=build(); print(tot); [print(s["id"],s["a"],s["b"]) for s in sc]
    elif mode=="test":
        R.test_frames("lantern3d_page",PLAN,[float(x) for x in sys.argv[2:]],pal=PALS["paper"],outdir="/tmp/lantern/test")
    elif mode=="full":
        print(R.render("lantern3d_page",PLAN,sys.argv[2],"/tmp/lantern/r",pal=PALS["paper"],reuse=(len(sys.argv)>3 and sys.argv[3]=="reuse")))
