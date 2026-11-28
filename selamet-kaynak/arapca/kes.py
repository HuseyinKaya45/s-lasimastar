# -*- coding: utf-8 -*-
"""Her kitap hadisini sayfadan kes -> ../ar/had/K<no>.png ; ../ar/had.json"""
import numpy as np, json, glob, collections, os, sys
from PIL import Image
import bol3
E=collections.defaultdict(list); SEL={}
for f in sorted(glob.glob('../ar/es/*.txt')):
    for l in open(f,encoding='utf8'):
        t=l.strip().split('|')
        if len(t)==4: E[int(t[0])].append(int(t[1])); SEL[int(t[1])]=t[2]
os.makedirs('../ar/had',exist_ok=True)
PAR=collections.defaultdict(list); sorun=[]; son=None
for pg in range(15,395):
    a,d=bol3.sayfa3(f'../ar/pg/p-{pg-1:03d}.png')
    if d is None: continue
    bas=[b for b in d['bas'] if b['tur']=='h']
    if len(bas)!=len(E[pg]) and len(d['bas'])==len(E[pg]): bas=d['bas']
    if len(bas)!=len(E[pg]): sorun.append((pg,len(E[pg]),len(bas))); 
    ys=[b['y']-50 for b in bas]
    orta=sorted(o for o in d['orta'] if not any(o[0]-5<=b['y']<=o[1]+5 for b in bas))
    def parca(ya,yb):
        # başlık bantlarını dışarıda bırak
        for o0,o1 in orta:
            if o0>=ya-5 and o0<yb: yb=min(yb,o0-2)
        if yb-ya<30: return None
        seg=a[ya:yb, max(0,d['colL']-14):d['colR']+14]
        rows=np.where(seg.sum(1)>0)[0]
        if len(rows)==0 or seg.sum()<400: return None
        seg=seg[rows[0]:rows[-1]+1]
        # alt/üst kenarda komşu satırdan taşan ince kırıntıları at
        for _ in range(2):
            rr=np.where(seg.sum(1)>0)[0]; B=[]
            for y in rr:
                if B and y-B[-1][1]<=3: B[-1][1]=y
                else: B.append([y,y])
            if len(B)>=2 and B[-1][1]-B[-1][0]<16: seg=seg[:B[-1][0]]
            rr=np.where(seg.sum(1)>0)[0]
            if len(rr)==0: return None
            seg=seg[rr[0]:rr[-1]+1]
        return seg
    # sayfa başı devam
    ilk=ys[0] if ys else d['alt']
    if son is not None and ilk-d['top']>45:
        p=parca(d['top'],ilk)
        if p is not None and p.shape[0]>40: PAR[son].append(p)
    if len(bas)==len(E[pg]):
        for k,(y,no) in enumerate(zip(ys,E[pg])):
            yb=ys[k+1] if k+1<len(ys) else d['alt']
            p=parca(max(d['top'],y),yb)
            if p is not None: PAR[no].append(p)
            son=no
    else: son=None
META={}
for no,ps in PAR.items():
    W=max(p.shape[1] for p in ps); H=sum(p.shape[0] for p in ps)+18*(len(ps)-1)
    M=np.zeros((H,W),bool); y=0
    for p in ps:
        M[y:y+p.shape[0], W-p.shape[1]:]=p; y+=p.shape[0]+18
    cs=np.where(M.sum(0)>0)[0]; M=M[:,cs[0]:cs[-1]+1]
    im=Image.fromarray((~M).astype(np.uint8)*255)
    w=round(im.width*0.5); h=round(im.height*0.5)
    im=im.resize((w,h),Image.LANCZOS).point(lambda v:255 if v>150 else 0).convert('1')
    im.save(f'../ar/had/K{no}.png',optimize=True)
    META[no]=[w,h,SEL.get(no,'-')]
json.dump(META,open('../ar/had.json','w'))
print('kesilen',len(META),'sorunlu sayfa',sorun,'boyut',sum(os.path.getsize(f) for f in glob.glob('../ar/had/*.png')))
print('eksik no',[n for n in range(1,1355) if n not in META][:30])
