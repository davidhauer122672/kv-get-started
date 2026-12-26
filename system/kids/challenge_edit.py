import subprocess as sp, soundfile as sf, numpy as np
from PIL import Image, ImageDraw, ImageFont
SR=44100; W,H=1080,1920; V=3
F='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
import os
FB='/usr/share/fonts/truetype/google-fonts/Poppins-Black.ttf'
if not os.path.exists(FB): FB=F
vo=[sf.read(f'vo_{V}_{i}.wav') for i in range(1,7)]
def trim(a):
    k=np.where(np.abs(a)>.01)[0]; return a[max(0,k[0]-200):k[-1]+1500]
vo=[(trim(a),r) for a,r in vo]; L=[len(a)/r for a,r in vo]
# scene cuts: list of (clip,start,end)
def fit(c,segs,need):
    return segs
S=[[(1,0,L[0]+.15)],
   [(2,.25,2.85),(2,3.5,3.5+max(.5,L[1]+.12-2.6))],
   [(3,.9,.9+min(4.05,L[2]+.15))],
   [(4,max(0,4.95-(L[3]+.15)),4.95)],
   [(5,4.98-(L[4]+.45),4.98)],
   [(6,0,5.95)]]
dur=[sum(e-s for _,s,e in x) for x in S]; st=np.cumsum([0]+dur); T=st[-1]
print('dur',[round(x,2) for x in dur],'total',round(T,2)); print('vo',[round(x,2) for x in L])
caps=[["LAST ONE AWAKE","WINS THIS GIANT","PANCAKE MOUNTAIN!"],["ONE RULE:","EYES CLOSE?","YOU'RE OUT!","GO!"],
 ["SNOW ON","HIS HEAD!","TOCK WON'T","STOP HOPPING!"],["UH OH...","HEAVY EYES...","WAIT...","WHO IS THAT?"],
 ["3","2","1","BOTH ASLEEP!","SO WHO WON?"],["THE BABY OWL WINS!","OWLS STAY UP","ALL NIGHT!","THE WINNER SHARES","EVERY PANCAKE!","WOULD YOU HAVE","STAYED AWAKE?"]]
wts=[[1.35,.85,1.05],[1,.8,.9,.55],[1.1,.8,.8,.9],[1.4,1.4,.7,1.0],[.45,.45,.45,.95,.8],[1,.8,.7,.95,1,.75,.8]]
badge=[None,"HOUR 1","HOUR 2","HOUR 5","HOUR 6","WINNER!"]
ev=[]
def txt(t,size,fill,stroke,sw,y,name,pill=None):
    im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im); f=ImageFont.truetype(FB,size)
    while d.textlength(t,font=f)>W-150: size-=4; f=ImageFont.truetype(FB,size)
    if pill:
        w=d.textlength(t,font=f); d.rounded_rectangle([W/2-w/2-38,y-size*.72,W/2+w/2+38,y+size*.72],36,fill=pill)
    d.text((W/2,y),t,font=f,fill=fill,anchor='mm',stroke_width=sw,stroke_fill=stroke); im.save(name)
n=0
for i in range(6):
    if badge[i] and i<5:
        txt(badge[i],62,'white','#000',0,250,f'o{n}.png',pill=(214,48,49,235) if i<5 else (244,160,0,240)); ev.append((f'o{n}.png',st[i],st[i+1])); n+=1
    w=np.array(wts[i]);t=st[i]+np.concatenate([[0],np.cumsum(w/w.sum()*(L[i]+.05))])
    for j,c in enumerate(caps[i]):
        big=c in '321'; e=t[j+1] if j<len(caps[i])-1 else (st[i+1] if i<5 else T)
        txt(c,300 if big else 104,'#FFD93B' if (j%2==0) else 'white','#2a1408',16 if big else 12,620 if big else (900 if i==5 else 430),f'o{n}.png'); ev.append((f'o{n}.png',t[j],e)); n+=1
txt('AI-animated',30,'#ffffffcc','#000',2,1500,'lab.png'); ev.append(('lab.png',0,T))
# audio
N=int(T*SR)+SR//10; mix=np.zeros(N); duck=np.ones(N)
def put(a,t,g=1.):
    i=int(t*SR); a=a[:max(0,N-i)]; mix[i:i+len(a)]+=a*g
def rs(a,r): return np.interp(np.arange(0,len(a)*SR/r)*r/SR,np.arange(len(a)),a)
for i,(a,r) in enumerate(vo):
    a=rs(a,r); a/=np.abs(a).max(); s=st[i]+(.05 if i else .0); put(a,s,.86); duck[int(s*SR):int(s*SR)+len(a)]=.45
def pluck(f,d=.45): 
    t=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)+.18*np.sin(6*np.pi*f*t))*np.exp(-t*9)*np.minimum(1,t*400)
note=lambda m:440*2**((m-69)/12)
ch=[[60,64,67],[65,69,72],[67,71,74],[60,64,67]]; mus=np.zeros(N); b=60/132/2; k=0; t=0
while t<T-.3:
    c=ch[(k//8)%4]; 
    if k%4==0: x=pluck(note(c[0]-12),.5)*.9
    else: x=pluck(note(c[[0,2,1,2,0,1,2,1][k%8]]+12),.35)*.55
    q=int(t*SR); mus[q:q+len(x)]+=x[:N-q]
    if k%2==1: h=np.random.randn(1200)*np.exp(-np.arange(1200)/180)*.12; mus[q:q+len(h)]+=h[:max(0,N-q)]
    k+=1;t+=b
# thin the music for the sleepy scene and the countdown
sl=slice(int(st[3]*SR),int(st[4]*SR)+int(1.3*SR)); mus[sl]*=.35
d2=np.convolve(duck,np.ones(4000)/4000,'same'); mix+=mus*.20*d2
def ding(f=1568): t=np.arange(int(.7*SR))/SR; return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.01*t))*np.exp(-t*6)
def whoosh():
    m=int(.28*SR); x=np.random.randn(m); x=np.convolve(x,np.ones(12)/12,'same'); return x*np.sin(np.linspace(0,np.pi,m))**2
for i in range(1,6): put(whoosh(),st[i]-.14,.22)
w=np.array(wts[4]);tt=st[4]+np.concatenate([[0],np.cumsum(w/w.sum()*(L[4]+.05))])
for j in range(3): put(ding(880),tt[j],.16)
for m,dl in((1047,0),(1319,.09),(1568,.18),(2093,.27)): put(ding(m),st[5]-.42+dl*.8,.10)
sf.write('mix.wav',np.tanh(mix*1.05),SR)
# video
segs=[x for s in S for x in s]; inp=[];fc='';
for c in range(1,7): inp+=['-i',f'c{c}.mp4']
for e in ev: inp+=['-loop','1','-t',str(T),'-i',e[0]]
inp+=['-i','mix.wav']
for i,(c,s,e) in enumerate(segs):
    z="" 
    fc+=f"[{c-1}:v]trim={s}:{e},setpts=PTS-STARTPTS,fps=30,scale={W}:{H}:flags=lanczos,unsharp=5:5:0.5,setsar=1[v{i}];[{c-1}:a]atrim={s}:{e},asetpts=PTS-STARTPTS,aresample={SR},aformat=channel_layouts=stereo[a{i}];"
fc+=''.join(f'[v{i}][a{i}]' for i in range(len(segs)))+f"concat=n={len(segs)}:v=1:a=1[b][ba];"; p='b'
for j,(f,s,e) in enumerate(ev):
    fc+=f"[{p}][{6+j}:v]overlay=0:0:enable='between(t,{s:.3f},{e-.001:.3f})'[x{j}];"; p=f'x{j}'
fc+=f"[ba]volume='if(gte(t,{st[5]-.05:.2f}),0.10,0.36)':eval=frame[ba2];[{6+len(ev)}:a]aformat=channel_layouts=stereo[mm];[ba2][mm]amix=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=8,aresample={SR}[out]"
sp.run(['ffmpeg','-y','-v','error',*inp,'-filter_complex',fc,'-map',f'[{p}]','-map','[out]','-t',str(T),'-c:v','libx264','-preset','medium','-crf','20','-maxrate','7M','-bufsize','14M','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','NT_CH01.mp4'],check=True)
