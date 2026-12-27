"""Cut a 2-column x N-row cartoon grid on white into transparent PNG tiles.
Usage: python3 cut_tiles.py grid.png out_dir left1,left2,... right1,right2,...
"""
import sys
import os as _os; sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); import no_cartoons; no_cartoons.require_realistic(None)  # D-134
import numpy as np
from PIL import Image
from scipy import ndimage
img=Image.open(sys.argv[1]).convert('RGB'); out=sys.argv[2]
L=sys.argv[3].split(','); R=sys.argv[4].split(',')
rows=len(L); W,H=img.size; a=np.asarray(img).astype(int)
for c,names in enumerate((L,R)):
    for r,name in enumerate(names):
        x0,x1=c*W//2,(c+1)*W//2; y0,y1=r*H//rows,(r+1)*H//rows
        cell=a[y0:y1,x0:x1]
        white=(cell.min(axis=2)>232)&(np.ptp(cell,axis=2)<18)
        lab,_=ndimage.label(white)
        border=set(lab[0,:])|set(lab[-1,:])|set(lab[:,0])|set(lab[:,-1]); border.discard(0)
        bg=np.isin(lab,list(border))
        fg=~bg; fl,n=ndimage.label(fg)
        if n==0: continue
        sizes=ndimage.sum(fg,fl,range(1,n+1)); keep=fl==(1+int(np.argmax(sizes)))
        keep=ndimage.binary_fill_holes(keep)
        alpha=ndimage.gaussian_filter(keep.astype(float),0.8)
        rgba=np.dstack([cell,(alpha*255).clip(0,255)]).astype(np.uint8)
        ys,xs=np.where(keep); pad=8
        crop=rgba[max(ys.min()-pad,0):ys.max()+pad,max(xs.min()-pad,0):xs.max()+pad]
        Image.fromarray(crop,'RGBA').save(f'{out}/{name}.png'); print(name,crop.shape)
