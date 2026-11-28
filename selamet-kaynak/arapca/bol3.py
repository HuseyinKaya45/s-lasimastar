# -*- coding: utf-8 -*-
import numpy as np, sys, json, collections, glob
from scipy import ndimage
import bol
def sayfa3(yol):
    a,res,dip=bol.sayfa(yol)
    if not res: return a,None
    top=min(p['y0'] for p in res); alt=max(p['y1'] for p in res)
    g=a[top:alt]
    xr=[];xl=[]
    for y in range(0,g.shape[0],3):
        r=np.where(g[y])[0]
        if len(r)>40: xr.append(int(r[-1])); xl.append(int(r[0]))
    hist=collections.Counter(round(x/8) for x in xr)
    colR=max(k for k,v in hist.items() if v>=max(hist.values())*0.35)*8+6
    hl=collections.Counter(round(x/8) for x in xl)
    colL=min(k for k,v in hl.items() if v>=max(hl.values())*0.35)*8-6
    lab,n=ndimage.label(g)
    S=[]
    for sl in ndimage.find_objects(lab):
        h=sl[0].stop-sl[0].start; w=sl[1].stop-sl[1].start
        if not(19<=w<=32 and 7<=h<=14 and w>=1.6*h): continue
        if g[sl].mean()<0.6: continue
        x0,x1=sl[1].start,sl[1].stop; yc=(sl[0].start+sl[0].stop)//2
        d=colR-x1
        if not(140<=d<=345): continue
        ya,yb=max(0,yc-18),min(g.shape[0],yc+18)
        if g[ya:yb,colR-95:colR+8].sum()>12: continue          # sağ girinti boş olmalı
        sag=g[max(0,yc-28):yc+28, x1+3:colR-95]
        cols=np.where(sag.sum(0)>0)[0]
        if len(cols)==0 or cols[0]>48 or (cols[-1]-cols[0])>170: continue   # tireden sonra hemen rakam
        sol=np.where(g[max(0,yc-12):yc+12].sum(0)>0)[0]
        xmin=int(sol[0]) if len(sol) else 0
        tur='h' if xmin<=colL+140 else 'b'
        S.append(dict(y=int(top+yc),x1=int(x1),d=int(d),tur=tur))
    S.sort(key=lambda s:s['y'])
    T=[]
    for s in S:
        if T and s['y']-T[-1]['y']<40: continue
        T.append(s)
    return a,dict(top=int(top),alt=int(alt),colL=int(colL),colR=int(colR),bas=T,orta=[(p['y0'],p['y1']) for p in res if p['orta']])
if __name__=='__main__':
    E=collections.defaultdict(list)
    for f in sorted(glob.glob('../ar/es/*.txt')):
        for l in open(f,encoding='utf8'):
            t=l.strip().split('|')
            if len(t)==4: E[int(t[0])].append((int(t[1]),t[2],t[3]))
    R={};uym=[]
    for pg in range(15,395):
        a,d=sayfa3(f'../ar/pg/p-{pg-1:03d}.png'); R[pg]=d
        n=sum(1 for b in d['bas'] if b['tur']=='h') if d else 0
        if n!=len(E[pg]): uym.append((pg,len(E[pg]),n,len(d['bas']) if d else 0))
    json.dump(R,open('../ar/bas3.json','w'))
    print('uymayan',len(uym)); print(uym)
