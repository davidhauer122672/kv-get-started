import sys, os, subprocess, json, math, random, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS=1080,1920,30
import json
CFG=json.load(open(sys.argv[1])); LUNA=CFG["clip"]; OUT=CFG["out"]; TOTAL=23.0; END=5.0
P="/usr/share/fonts/truetype/google-fonts/"
F_CAP=ImageFont.truetype(P+"Poppins-Bold.ttf",88); F_H=ImageFont.truetype(P+"Poppins-Bold.ttf",96)
F_M=ImageFont.truetype(P+"Poppins-Medium.ttf",50); F_S=ImageFont.truetype(P+"Poppins-Medium.ttf",34)
F_N=ImageFont.truetype(P+"Poppins-Bold.ttf",200); EMO=ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf",109)
CREAM=(250,244,230); GOLD=(255,214,102); SOFT=(200,212,235)
def run(c): subprocess.run(c,check=True)
# 1) extract Luna frames at 30fps, crop to 9:16
[os.remove(x) for x in __import__("glob").glob("lf_*.png")]
run(["ffmpeg","-y","-loglevel","error","-i",LUNA,"-vf",f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}","lf_%04d.png"])
run(["ffmpeg","-y","-loglevel","error","-i",LUNA,"-vn","-ac","1","-ar","44100","voice.wav"])
import glob; lframes=sorted(glob.glob("lf_*.png"))[:int(CFG.get("hook_max",10)*FPS)]; LN=len(lframes)
def outline_text(d,xy,s,f,fill,stroke=8):
    d.text(xy,s,font=f,fill=fill,stroke_width=stroke,stroke_fill=(0,0,0))
def tag(im):
    d=ImageDraw.Draw(im); s="AI-generated host"; w=d.textlength(s,font=F_S)
    d.rounded_rectangle([40,60,40+w+40,60+60],radius=30,fill=(0,0,0,150) if im.mode=="RGBA" else (20,20,30))
    d.text((60,70),s,font=F_S,fill=CREAM)
words=CFG["hook_text"].split()
def caption_frame(img,t,dur):
    # show 3-word groups, highlight current word
    d=ImageDraw.Draw(img); n=len(words); idx=min(n-1,int(t/dur*n))
    g0=(idx//3)*3; group=words[g0:g0+3]
    widths=[d.textlength(w_+" ",font=F_CAP) for w_ in group]; x=(W-sum(widths))/2; y=1240
    for j,w_ in enumerate(group):
        outline_text(d,(x,y),w_,F_CAP,GOLD if g0+j==idx else CREAM); x+=widths[j]
def night_bg():
    random.seed(4); im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H; d.line([(0,y),(W,y)],fill=(int(12+26*t),int(20+42*t),int(48+52*t)))
    for _ in range(170):
        x,y=random.randint(0,W),random.randint(0,H); r=random.choice([1,2,2,3]); a=random.randint(100,220); d.ellipse([x-r,y-r,x+r,y+r],fill=(a,a,a+15 if a<240 else 255))
    return im
BG=night_bg()
last=Image.open(lframes[-1]).convert("RGB")
bubble=last.crop((W//2-330,300,W//2+330,960)).resize((230,230),Image.LANCZOS)
m=Image.new("L",(230,230),0); ImageDraw.Draw(m).ellipse([0,0,229,229],fill=255)
def emoji(ch,size):
    t=Image.new("RGBA",(160,160),(0,0,0,0)); ImageDraw.Draw(t).text((10,10),ch,font=EMO,embedded_color=True); t=t.crop(t.getbbox())
    return t.resize((size,int(size*t.height/t.width)),Image.LANCZOS)
def almond(size):
    t=Image.new("RGBA",(size,size),(0,0,0,0)); d=ImageDraw.Draw(t)
    pts=[(size/2+(size*0.32)*math.sin(a)*(1-0.35*math.cos(a)),size/2-(size*0.45)*math.cos(a)) for a in np.linspace(0,2*math.pi,80)]
    d.polygon(pts,fill=(196,140,86)); return t
items=[(i.get("emoji"),i["title"],i["fact"]) for i in CFG["items"]]
ICONS=[emoji(e,300) if e else almond(300) for e,_,_ in items]
def wrap(d,s,f,maxw):
    out=[];cur=""
    for w_ in s.split():
        t=(cur+" "+w_).strip()
        if d.textlength(t,font=f)<=maxw: cur=t
        else: out.append(cur); cur=w_
    out.append(cur); return out
def item_frame(i,a):
    im=BG.copy(); d=ImageDraw.Draw(im); e,name,why=items[i]
    s=min(1,a*5); sc=0.6+0.4*(1-(1-s)**3)
    n=str(i+1); d.text(((W-d.textlength(n,font=F_N))/2,300),n,font=F_N,fill=(255,214,102))
    ic=ICONS[i]; ic2=ic.resize((int(ic.width*sc),int(ic.height*sc)),Image.LANCZOS); im.paste(ic2,((W-ic2.width)//2,620+(300-ic2.height)//2),ic2)
    y=1000
    for ln in wrap(d,name,F_H,960): outline_text(d,((W-d.textlength(ln,font=F_H))/2,y),ln,F_H,CREAM,6); y+=115
    if a>0.15:
        for ln in wrap(d,why,F_M,900): d.text(((W-d.textlength(ln,font=F_M))/2,y+20),ln,font=F_M,fill=SOFT); y+=66
    im.paste(bubble,(W-290,1560),m); d.ellipse([W-292,1558,W-58,1792],outline=GOLD,width=5)
    d.text((60,1700),CFG.get("footer","Not medical advice"),font=F_S,fill=(160,175,205))
    tag(im); return im
def end_frame():
    im=BG.copy(); d=ImageDraw.Draw(im); y=640
    for ln in wrap(d,CFG["cta_title"],F_H,940): outline_text(d,((W-d.textlength(ln,font=F_H))/2,y),ln,F_H,CREAM,6); y+=118
    d.text(((W-d.textlength(CFG["cta_line"],font=F_M))/2,y+40),CFG["cta_line"],font=F_M,fill=GOLD)
    s=CFG["cta_follow"]; 
    for k,ln in enumerate(wrap(d,s,F_M,900)): d.text(((W-d.textlength(ln,font=F_M))/2,1300+k*66),ln,font=F_M,fill=SOFT)
    im.paste(bubble,((W-230)//2,1500),m); d.ellipse([(W-230)//2-2,1498,(W+230)//2+2,1732],outline=GOLD,width=5)
    tag(im); return im
import os, shutil; shutil.rmtree("fr",ignore_errors=True); os.makedirs("fr"); k=0
for f in range(LN):
    im=Image.open(lframes[f]).convert("RGB"); caption_frame(im,f/FPS,LN/FPS); tag(im); im.save(f"fr/{k:05d}.jpg",quality=90); k+=1
voice_len=LN/FPS
ITEM=(TOTAL-END-LN/FPS)/len(items)
for i in range(len(items)):
    n=int(round(ITEM*FPS)); cache={}
    for f in range(n):
        a=f/n; key=round(min(a,0.25),2)
        if key not in cache: cache[key]=item_frame(i,a)
        cache[key].save(f"fr/{k:05d}.jpg",quality=90); k+=1
E=end_frame()
while k<int(TOTAL*FPS): E.save(f"fr/{k:05d}.jpg",quality=90); k+=1
total=k/FPS
sr=44100; t=np.linspace(0,total,int(sr*total),endpoint=False)
notes=[174.61,220.0,261.63,329.63]; pad=sum(np.sin(2*np.pi*f_*t)*(0.5+0.5*np.sin(2*np.pi*0.07*t+i)) for i,f_ in enumerate(notes)); pad/=np.max(np.abs(pad))
env=np.minimum(1,np.minimum(t/1.5,(total-t)/2)); duck=np.where(t<voice_len,0.25,1.0); pad=pad*env*duck*0.16
with wave.open("voice.wav") as w_: v=np.frombuffer(w_.readframes(w_.getnframes()),dtype=np.int16).astype(np.float32)/32768
mix=pad.copy(); mix[:len(v)]+=v[:len(mix)]*0.95; mix=np.clip(mix,-1,1)
with wave.open("mix.wav","w") as w_: w_.setnchannels(1); w_.setsampwidth(2); w_.setframerate(sr); w_.writeframes((mix*32767).astype(np.int16).tobytes())
run(["ffmpeg","-y","-loglevel","error","-framerate",str(FPS),"-i","fr/%05d.jpg","-i","mix.wav","-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",OUT])
print(k,total,voice_len)
