#!/usr/bin/env python3
import json, math, pathlib, wave
import numpy as np

ROOT=pathlib.Path("$HOME/visual-video/production/personal-agent-explainer")
manifest=json.loads((ROOT/"build/audio-manifest.json").read_text())
fps=30
intro=1.5
gap=8/fps
starts=[]
cursor=intro
for i,row in enumerate(manifest):
    starts.append(cursor)
    cursor += row["duration"] + (gap if i < len(manifest)-1 else 0)
total=cursor+5.0
sr=48000
n=int(total*sr)
t=np.arange(n,dtype=np.float32)/sr
mix=np.zeros(n,dtype=np.float32)

# Restrained original synth pad: one chord per narrative section.
chords=[
    [110.00,164.81,220.00],
    [98.00,146.83,196.00],
    [130.81,164.81,196.00],
    [87.31,130.81,174.61],
    [110.00,146.83,220.00],
    [98.00,146.83,196.00],
]
for i,start in enumerate(starts):
    end=starts[i+1] if i+1<len(starts) else total
    mask=(t>=start)&(t<end)
    local=t[mask]-start
    length=max(end-start,0.001)
    fade_in=np.clip(local/1.8,0,1)
    fade_out=np.clip((length-local)/2.2,0,1)
    env=np.minimum(fade_in,fade_out)
    chord=chords[i]
    pad=np.zeros_like(local)
    for j,f in enumerate(chord):
        pad += (0.66/(j+1))*np.sin(2*np.pi*f*local + j*0.25)
        pad += (0.16/(j+1))*np.sin(2*np.pi*(f*2.003)*local + j*0.4)
    mix[mask] += pad*env*0.035

# Soft low pulse every 1.6 seconds; it supports pace without becoming a beat track.
for beat in np.arange(0.8,total,1.6):
    idx0=int(beat*sr); length=int(0.32*sr)
    if idx0>=n: continue
    count=min(length,n-idx0)
    local=np.arange(count,dtype=np.float32)/sr
    env=np.exp(-local*10)
    pulse=np.sin(2*np.pi*(62-14*local)*local)
    mix[idx0:idx0+count] += pulse*env*0.022

# Small inharmonic chimes at scene transitions and six-step reveals.
events=list(starts[1:])+[starts[2]+3.0,starts[2]+5.5,starts[2]+8.0,starts[2]+10.5,starts[2]+13.0,starts[2]+15.5]
for k,event in enumerate(events):
    idx0=int(event*sr)
    length=int(0.62*sr)
    if idx0>=n: continue
    count=min(length,n-idx0)
    local=np.arange(count,dtype=np.float32)/sr
    env=np.exp(-local*7.5)
    f=740+((k%5)*93)
    bell=(np.sin(2*np.pi*f*local)+0.34*np.sin(2*np.pi*f*2.76*local)+0.16*np.sin(2*np.pi*f*5.4*local))
    mix[idx0:idx0+count] += bell*env*0.018

# A quiet filtered-noise whoosh before the cascade and the key insight.
rng=np.random.default_rng(20261211)
noise=rng.normal(0,1,n).astype(np.float32)
# Simple moving-average smoothing to keep only a soft low-mid texture.
kernel=np.ones(160,dtype=np.float32)/160
soft=np.convolve(noise,kernel,mode="same").astype(np.float32)
for event in [starts[3]-0.55, starts[4]-0.45]:
    idx0=max(0,int(event*sr)); length=int(0.8*sr); count=min(length,n-idx0)
    local=np.arange(count,dtype=np.float32)/sr
    env=np.sin(np.pi*np.clip(local/0.8,0,1))**1.5
    mix[idx0:idx0+count] += soft[idx0:idx0+count]*env*0.10

# Gentle fade at the head and tail; no clipped samples.
mix *= np.clip(t/1.5,0,1)
mix *= np.clip((total-t)/2.0,0,1)
peak=float(np.max(np.abs(mix)))
if peak>0: mix *= min(0.72,0.72/peak)

stereo=np.stack([mix,mix*0.985],axis=1)
pcm=np.clip(stereo*32767,-32768,32767).astype("<i2")
out=ROOT/"public/audio/music.wav"
with wave.open(str(out),"wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm.tobytes())

events_json={"duration":total,"events":[{"t":s,"name":f"scene-{i+1}-start"} for i,s in enumerate(starts)]}
events_json["events"] += [{"t":starts[2]+3.0+2.5*i,"name":f"loop-step-{i+1}"} for i in range(6)]
(ROOT/"build/events.json").write_text(json.dumps(events_json,ensure_ascii=False,indent=2))
print(json.dumps({"duration":total,"starts":starts,"music":str(out),"peak_before_normalize":peak},ensure_ascii=False,indent=2))
