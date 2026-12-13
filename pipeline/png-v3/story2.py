"""Faster-format story runner.  python3 story2.py <story> plan | test <t...> | full <out.mp4> [reuse]
<story>.py must define S (script list) and html().  Narration: Kokoro am_michael, speed ~1.17, short pauses,
first line starts almost at once so the hook is heard and read in the first 2 seconds."""
import sys, os, json, importlib
sys.path.insert(0, "/home/claude/png-v3"); sys.path.insert(0, "/home/claude/tts")
import tts as T
from ww import chars
from pals import PALS

SID = 6
FIRST_LEAD, LEAD, TAIL, LASTTAIL = 0.12, 0.18, 0.22, 1.7

def build(name, S):
    out = f"/tmp/{name}"; os.makedirs(out, exist_ok=True)
    t = 0.0; scenes = []; clips = []
    for i, s in enumerate(S):
        wav = f"{out}/v{i+1}.wav"
        d = T.speak(s.get("say", s["text"]), wav, sid=SID, speed=s.get("sp", 1.17))
        lead = FIRST_LEAD if i == 0 else LEAD
        tail = LASTTAIL if s.get("last") else TAIL
        dur = lead + d + tail + s.get("pause", 0)
        text = s["text"]
        fs = 66 if len(text) <= 40 else (62 if len(text) <= 55 else 56)
        sc = dict(id=i+1, a=round(t, 3), b=round(t+dur, 3), ta=(round(-0.15*d*0.5, 3) if i == 0 else round(t+lead, 3)), td=round(d*(0.5 if i == 0 else 0.85), 3), words=chars(text, s.get("hl", [])), fs=fs)
        scenes.append(sc); clips.append((wav, t+lead)); t += dur
    total = round(t, 2)
    json.dump(dict(scenes=scenes, total=total, clips=clips), open(f"{out}/plan.json", "w"))
    return scenes, total

if __name__ == "__main__":
    import story_run as R
    name, mode = sys.argv[1], sys.argv[2]
    mod = importlib.import_module(name)
    plan = f"/tmp/{name}/plan.json"
    if mode == "plan":
        sc, tot = build(name, mod.S); print(tot); [print(s["id"], s["a"], s["b"]) for s in sc]
    elif mode == "test":
        R.test_frames(name, plan, [float(x) for x in sys.argv[3:]], pal=PALS["paper"], outdir=f"/tmp/{name}/test")
    elif mode == "full":
        print(R.render(name, plan, sys.argv[3], f"/tmp/{name}/r", pal=PALS["paper"], reuse=(len(sys.argv) > 4 and sys.argv[4] == "reuse")))
