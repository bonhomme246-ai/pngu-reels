import sherpa_onnx, wave, numpy as np, os, hashlib
D="/home/claude/tts/kokoro-en-v0_19"
_t=None
def tts():
    global _t
    if _t is None:
        cfg=sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(
            kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(model=f"{D}/model.onnx",voices=f"{D}/voices.bin",tokens=f"{D}/tokens.txt",data_dir=f"{D}/espeak-ng-data"),
            num_threads=4,provider="cpu"))
        _t=sherpa_onnx.OfflineTts(cfg)
    return _t
def speak(text,path,sid=6,speed=0.88):
    a=tts().generate(text,sid=sid,speed=speed)
    s=np.array(a.samples,dtype=np.float32); s=np.clip(s,-1,1)
    with wave.open(path,"wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(a.sample_rate); w.writeframes((s*32767).astype(np.int16).tobytes())
    return len(s)/a.sample_rate
if __name__=="__main__":
    import sys
    os.makedirs("samples",exist_ok=True)
    line="Three lies rejection tells you. The lie. No means I'm not good enough. The truth. It means this door wasn't yours. Not that you aren't enough."
    for name,sid in [("michael",6),("adam",5),("george",9),("nicole",2)]:
        print(name,round(speak(line,f"samples/{name}.wav",sid=sid),2))
