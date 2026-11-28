# -*- coding: utf-8 -*-
"""Arapça kitabın sayfalarını paragraflara (hadislere) ayırır -> ../ar/par.json"""
import numpy as np, sys, json, os
from PIL import Image
def sayfa(yol):
    a=np.asarray(Image.open(yol).convert('L'))<128
    H,W=a.shape
    a=a.copy(); a[:,:60]=False; a[:,W-60:]=False; a[:40]=False; a[H-40:]=False
    rs=a.sum(1)
    B=[];ic=False
    for y in range(H):
        if rs[y]>1 and not ic: y0=y; ic=True
        elif rs[y]<=1 and ic: ic=False; B.append([y0,y])
    if ic: B.append([y0,H])
    B=[b for b in B if a[b[0]:b[1]].sum()>150]
    # cetvel çizgileri: ince + geniş
    def cizgi(b):
        seg=a[b[0]:b[1]]; cs=np.where(seg.sum(0)>0)[0]
        return (b[1]-b[0])<=14 and len(cs)>300 and seg.sum()>0.5*(b[1]-b[0])*len(cs)*0.5
    out=[]
    # üst bilgi: içinde uzun yatay çizgi olan ilk bant
    def uzuncizgi(b):
        seg=a[b[0]:b[1]]; w=seg.sum(1).max(); return w>900
    i=0
    for k,b in enumerate(B[:4]):
        if b[0]<450 and (cizgi(b) or uzuncizgi(b)): i=k+1
    govde=[]; dip=None
    for b in B[i:]:
        if cizgi(b): dip=b[0]; break
        govde.append(b)
    # paragraflar: boşluk < 26 ise aynı paragraf
    P=[]
    for b in govde:
        if P and b[0]-P[-1][1]<26: P[-1][1]=b[1]
        else: P.append(list(b))
    res=[]
    if not P: return a,res,dip
    def xr(y0,y1):
        cs=np.where(a[y0:y1].sum(0)>1)[0]
        return (int(cs[0]),int(cs[-1])) if len(cs) else (0,0)
    colL=min(xr(*p)[0] for p in P); colR=max(xr(*p)[1] for p in P)
    for y0,y1 in P:
        x0,x1=xr(y0,y1)
        fx0,fx1=xr(y0,min(y1,y0+70))
        h=y1-y0
        orta=(x0-colL>120 and colR-x1>120)
        res.append(dict(y0=int(y0),y1=int(y1),x0=x0,x1=x1,h=int(h),orta=bool(orta),gir=int(colR-fx1)))
    return a,res,dip
if __name__=='__main__':
    D={}
    for n in range(399):
        a,res,dip=sayfa(f'../ar/pg/p-{n:03d}.png')
        D[n+1]=dict(p=res,dip=dip)
    json.dump(D,open('../ar/par.json','w'))
    import collections
    tot=sum(1 for d in D.values() for p in d['p'] if not p['orta'])
    print('paragraf',tot,'başlık',sum(1 for d in D.values() for p in d['p'] if p['orta']))
    for n in (30,31,32):
        print(n,D[n]['dip'],[(p['y0'],p['y1'],p['orta'],p['gir']) for p in D[n]['p']])
