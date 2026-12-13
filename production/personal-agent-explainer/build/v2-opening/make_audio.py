from pathlib import Path
import sys, wave, json
import numpy as np
ROOT=Path("$HOME/visual-video/production/personal-agent-explainer")
sys.path.insert(0,str(ROOT/"upstream/skills/code-video/scripts"))
from synth import Mix, thud, tap, whoosh, chime, envelope_follow

def read_wav(path):
    with wave.open(str(path),"rb") as w:
        channels=w.getnchannels(); rate=w.getframerate(); width=w.getsampwidth(); n=w.getnframes()
        raw=w.readframes(n)
    if rate != 48000 or width != 2:
        raise ValueError(f"Expected 48kHz 16-bit WAV: {path} {rate=} {width=}")
    arr=np.frombuffer(raw,dtype="<i2").astype(np.float64)/32768.0
    if channels>1: arr=arr.reshape(-1,channels)
    return arr

duration=15.0
voice=read_wav(ROOT/"public/audio/v2-opening/voice-v2-01.wav")
music=read_wav(ROOT/"public/audio/music.wav")[:int(duration*48000)]
voice_mono=voice if voice.ndim==1 else voice.mean(axis=1)
env=envelope_follow(voice_mono,attack=0.025,release=0.28)
env=np.pad(env,(0,max(0,int(duration*48000)-len(env))))[:int(duration*48000)]

music_bus=Mix(duration)
music_bus.add(music,at=0,gain=0.12)
music_bus.duck(env,depth_db=10)
music_bus.fade(fin=0.3,fout=1.2)

events=json.loads((ROOT/"build/v2-opening/events.json").read_text())["events"]
sfx=Mix(duration)
for e in events:
    kind=e["type"]; t=e["t"]; gain=e.get("gain",0.1)
    if kind=="thud":
        sound=thud(dur=0.38,seed=e.get("seed",1)); sfx.add(sound,at=t,gain=gain)
    elif kind=="tap":
        sound=tap(freq=e.get("freq",1100),dur=0.09); sfx.add(sound,at=t,gain=gain,pan=e.get("pan",0))
    elif kind=="whoosh":
        sound=whoosh(dur=0.52,f_lo=e.get("f_lo",260),f_hi=e.get("f_hi",2200),seed=e.get("seed",1)); sfx.add(sound,at=t,gain=gain)
    elif kind=="chime":
        sound=chime(freq=e.get("freq",660),dur=1.25); sfx.add(sound,at=t,gain=gain,pan=e.get("pan",0))
    else:
        raise ValueError(f"Unknown sound event: {kind}")
sfx.fade(fin=0.02,fout=0.7)

final=Mix(duration)
final.add(voice,at=0,gain=0.92)
final.add(music_bus.buf,at=0,gain=1.0)
final.add(sfx.buf,at=0,gain=1.0)
out=ROOT/"build/v2-opening/mix-pre.wav"
final.write(str(out),peak=0.92)
print({"voice_seconds":len(voice)/48000,"events":events,"output":str(out)})

