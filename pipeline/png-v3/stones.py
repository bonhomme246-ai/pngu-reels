"""The Stones: script, narration plan, CLI.  python3 stones.py plan | test <times> | full <out.mp4>"""
import sys, os, json
sys.path.insert(0,"/home/claude/png-v3"); sys.path.insert(0,"/home/claude/tts")
import tts as T
from ww import chars, idx_of
from pals import PALS

SID=6
LEAD, TAIL, LASTTAIL = 0.35, 0.3, 2.0
S=[
 dict(text="He was climbing a hill with a heavy sack on his back.", hl=["heavy sack"], sp=1.02),
 dict(text="Every regret, every harsh word, every failure became a stone in the sack.", hl=["stone"], sp=1.0, pause=0.2),
 dict(text="He thought carrying them was what made him strong.", hl=["strong"], sp=1.0, pause=0.3),
 dict(text="But the hill kept getting steeper, and his steps kept getting slower.", hl=["slower"], sp=1.0, pause=0.3),
 dict(text="Then he stopped. He couldn’t take one more step.", say="Then he stopped. He couldn't take one more step.", hl=["couldn’t"], sp=0.95, pause=0.6),
 dict(text="So he set the sack down.", hl=["set the sack down"], sp=0.93, pause=1.0),
 dict(text="He didn’t throw the stones away. He just stopped carrying them.", say="He didn't throw the stones away. He just stopped carrying them.", hl=["stopped carrying"], sp=0.98, pause=0.4),
 dict(text="And the hill got easier.", hl=["easier"], sp=0.95, pause=0.4),
 dict(text="Strong doesn’t mean carrying everything. Put something down, and keep going.", say="Strong doesn't mean carrying everything. Put something down, and keep going.", hl=["Put something down"], sp=0.98, pause=0.3),
 dict(text="Never give up on you.", hl=["you"], sp=0.9, last=True),
]
PLAN="/tmp/stones/plan.json"

def build(outdir="/tmp/stones"):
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
        if i==1: sc["chipIdx"]=[idx_of(text,"regret,"),idx_of(text,"harsh"),idx_of(text,"failure")]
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
        R.test_frames("stones3d_page",PLAN,[float(x) for x in sys.argv[2:]],pal=PALS["paper"],outdir="/tmp/stones/test")
    elif mode=="full":
        print(R.render("stones3d_page",PLAN,sys.argv[2],"/tmp/stones/r",pal=PALS["paper"],reuse=(len(sys.argv)>3 and sys.argv[3]=="reuse")))
