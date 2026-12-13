#!/usr/bin/env python3
"""Private owner-voice pilot. Never publishes voice, source audio or generated media.
Prerequisites: FFmpeg, Python 3.10+, numpy, MLX-Audio TTS on Apple Silicon.
Use only a verified single-speaker recording of the consenting owner.
"""
import argparse, hashlib, json, math, os, platform, shutil, subprocess, wave
from pathlib import Path
BASE=Path(__file__).resolve().parent
RATE=24000
FPS=30
SAMPLES_PER_FRAME=RATE//FPS
MODEL="mlx-community/Qwen3-TTS-12Hz-0.6B-Base-bf16"
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,obj):
    tmp=p.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding="utf-8")
    tmp.replace(p)
def read_wav(p):
    with wave.open(str(p),"rb") as w:
        if (w.getnchannels(),w.getsampwidth(),w.getframerate())!=(1,2,RATE):
            raise ValueError("Expected 24kHz mono PCM16: "+str(p))
        return w.readframes(w.getnframes())
def write_wav(p,raw):
    with wave.open(str(p),"wb") as w:
        w.setparams((1,2,RATE,0,"NONE","not compressed"))
        w.writeframes(raw)
def ffmpeg(cmd):
    subprocess.run([os.environ.get("FFMPEG","ffmpeg"),"-nostdin","-hide_banner","-loglevel","error",*map(str,cmd)],check=True)
def timestamp(frames):
    ms=round(frames*1000/FPS)
    h,ms=divmod(ms,3600000);m,ms=divmod(ms,60000);s,ms=divmod(ms,1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--source",type=Path,required=True)
    ap.add_argument("--start",type=float,required=True)
    ap.add_argument("--end",type=float,required=True)
    ap.add_argument("--ref-text-file",type=Path,required=True)
    ap.add_argument("--verified-owner-only",action="store_true",required=True,
        help="Operator verified this exact audio range is only the consenting owner's voice.")
    ap.add_argument("--model",default=MODEL)
    ap.add_argument("--out",type=Path,default=Path.home()/".local/share/intelligent-growth/private-voice/P01")
    ap.add_argument("--prepare-only",action="store_true")
    a=ap.parse_args()
    os.umask(0o077)
    out=a.out.expanduser().resolve()
    # Refuse outputs inside any Git working tree, including ignored folders.
    if any((x/".git").exists() for x in [out,*out.parents]):
        raise SystemExit("Private audio must be outside Git working trees")
    if not 5<=a.end-a.start<=15 or a.start<0:
        raise SystemExit("Choose one verified clean owner-only span of 5–15 seconds")
    ref_text=a.ref_text_file.read_text(encoding="utf-8").strip()
    if not ref_text:raise SystemExit("Exact transcript of chosen reference span required")
    out.mkdir(parents=True,exist_ok=True);out.chmod(0o700)
    ref=out/"reference.wav"
    ffmpeg(["-y","-ss",a.start,"-i",a.source,"-t",a.end-a.start,"-vn","-ac",1,"-ar",RATE,"-c:a","pcm_s16le",ref])
    raw=read_wav(ref)
    seconds=len(raw)/(2*RATE)
    if seconds<4.95:raise SystemExit("Reference audio missing or too short")
    # Audio reference is private. Only a hash and duration are stored in public-safe output.
    (out/"reference.txt").write_text(ref_text,encoding="utf-8")
    save(out/"reference-meta.json",{"sha256":sha(ref),"duration_s":seconds,"owner_only_verified":True,
                                    "source_start":a.start,"source_end":a.end})
    if a.prepare_only:
        print("Private reference prepared; voice synthesis not performed")
        return
    if platform.system()!="Darwin" or platform.machine()!="arm64":
        raise SystemExit("This entrypoint requires Apple Silicon; select a compatible local engine first")
    import numpy as np
    from mlx_audio.tts.utils import load_model
    pilot=json.loads((BASE/"pilot.json").read_text())
    model=load_model(a.model)
    if pilot.get("face") is not False:raise ValueError("Faceless pilot required")
    manifest=[];whole=bytearray();cursor=0;srt=[]
    for scene in pilot["scenes"]:
        text=scene["text"];ident=scene["id"];path=out/f"scene-{ident}.wav"
        cp=out/f"scene-{ident}.json"
        key=hashlib.sha256(json.dumps([sha(ref),ref_text,a.model,text],ensure_ascii=False).encode()).hexdigest()
        existing=json.loads(cp.read_text()) if cp.exists() else {}
        if not(path.exists() and existing.get("input_key")==key and existing.get("sha256")==sha(path)):
            results=list(model.generate(text=text,ref_audio=str(ref),ref_text=ref_text))
            chunks=[]
            for r in results:
                x=np.asarray(r.audio,dtype=np.float32).reshape(-1)
                if not len(x) or not np.isfinite(x).all():raise RuntimeError("Invalid synthesis")
                sr=int(getattr(r,"sample_rate",getattr(model,"sample_rate",RATE)))
                if sr!=RATE:raise RuntimeError("Unexpected sample rate; explicit resampling required")
                chunks.append(x)
            if not chunks:raise RuntimeError("No audio generated")
            x=np.concatenate(chunks)
            if len(x)<RATE//2 or np.max(np.abs(x))<0.001:
                raise RuntimeError("Empty or nearly silent synthesis")
            pcm=np.clip(x,-1,1)
            write_wav(path,(pcm*32767).astype("<i2").tobytes())
            save(cp,{"input_key":key,"sha256":sha(path),"status":"generated-needs-listening"})
        raw=read_wav(path);n=len(raw)//2
        # Actual generated audio drives the video timeline. Add a short pause and
        # round to a whole video frame; never speed-stretch voice to old cut times.
        spoken_frames=math.ceil(n/SAMPLES_PER_FRAME)
        duration_frames=math.ceil((n+round(RATE*.18))/SAMPLES_PER_FRAME)
        padded=duration_frames*SAMPLES_PER_FRAME
        whole.extend(raw);whole.extend(b"\0\0"*(padded-n))
        manifest.append({"id":ident,"start_frame":cursor,"end_frame":cursor+duration_frames,
                         "spoken_end_frame":cursor+spoken_frames,"audio":path.name,
                         "text":text,"visual":scene["visual"]})
        srt.extend([str(len(manifest)),timestamp(cursor)+" --> "+timestamp(cursor+spoken_frames),text,""])
        cursor+=duration_frames
        save(out/"timeline.json",{"fps":FPS,"sample_rate":RATE,"frames":cursor,"scenes":manifest,"status":"partial-needs-listening"})
        print(ident,round(n/RATE,2),"seconds; independently checkpointed",flush=True)
    write_wav(out/"narration.wav",bytes(whole))
    assert len(read_wav(out/"narration.wav"))//2==cursor*SAMPLES_PER_FRAME
    (out/"scene-subtitles.srt").write_text("\n".join(srt),encoding="utf-8")
    save(out/"timeline.json",{"fps":FPS,"sample_rate":RATE,"frames":cursor,"scenes":manifest,
        "status":"generated-needs-owner-listening-and-word-alignment",
        "voice_sha256":sha(out/"narration.wav")})
    print("Narration generated; listen before rendering. No final video claimed.")
if __name__=="__main__":main()
