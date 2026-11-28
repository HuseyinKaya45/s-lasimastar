# -*- coding: utf-8 -*-
"""Sayfa -> metin satırları + Arapça/şekil kırpıntıları. Çıktı: ara/VV.json, crop/VV/*.png"""
import re,sys,json,math,os,collections
import numpy as np
from PIL import Image
sys.path.insert(0,'.')
from oku import sayfalar
HARF='A-Za-zÇĞİÖŞÜçğıöşüâîûÂÎÛêôÊÔ'
SESLI=set('aeıioöuüâîûêôAEIİOÖUÜÂÎÛÊÔ')
KENAR='“”«»()[]{},.;:!?\'’‘`´"-–—…·'
R_SAYI=re.compile(r"^/?\d+([/.,\-:]\d+)*/?(['’‘]?[a-zçğıöşü]{1,6})?$")
R_KEL=re.compile(rf"^[{HARF}]+((['’‘]?-|['’‘])[{HARF}]+)*['’‘]?$")
R_KIS=re.compile(r"^([A-Za-zÇŞİıçş]{1,3}\.)+[A-Za-z]{0,3}\.?$")
R_KIS2=re.compile(r"^[“\"«(]*\(?([A-Za-zÇŞİıçş]{1,3} ?\.){2,}[A-Za-z]?\)?['’‘]?[a-zçğıöşü]{0,7}[”\"».,;:!?)]*$")
def cekirdek(t): return t.replace('\xad','').strip(KENAR)
def bicim(t):
    """'i' iyi, 'n' nötr (yalnız noktalama), 'k' kötü"""
    if R_KIS2.match(t): return 'i'
    c=cekirdek(t)
    if not c: return 'n' if all(ch in KENAR+'\xad' for ch in t) else 'k'
    c=re.sub(r'(?<=\w)[()](?=\w)','',c)
    c=re.sub(r"(?<=[^\W\d_]['’‘])\d{1,3}$|(?<=[^\W\d_])\d{1,3}$",'',c)
    if R_SAYI.match(c) or R_KIS.match(c): return 'i'
    if not R_KEL.match(c): return 'k'
    harf=[ch for ch in c if ch.isalpha()]
    if len(harf)>=3 and not any(ch in SESLI for ch in harf): return 'k'
    if not c.isupper():
        for a,b in zip(c,c[1:]):
            if b.isupper() and a.isalpha(): return 'k'      # jU, aJ gibi
    return 'i'
def anahtar(w): return re.sub(r"[’‘`´]","'",w).lower()
class Uclu:
    def __init__(s): s.c3=collections.Counter(); s.c2=collections.Counter(); s.kel=collections.Counter()
    def ogren(s,w):
        s.kel[anahtar(w)]+=1
        w='^^'+w.lower()+'$'
        for i in range(len(w)-2): s.c3[w[i:i+3]]+=1; s.c2[w[i:i+2]]+=1
    def puan(s,w):
        w='^^'+w.lower()+'$'; t=0
        for i in range(len(w)-2): t+=math.log((s.c3[w[i:i+3]]+0.05)/(s.c2[w[i:i+2]]+0.05*40))
        return t/(len(w)-2)
def cilt(v,model=None,sadece=None,yaz=True):
    egit=model is None
    M=model or Uclu()
    os.makedirs(f'crop/{v}',exist_ok=True)
    out=[]
    for no,W,H,L in sayfalar(v):
        if sadece and no not in sadece: continue
        segs=[]
        for l in L:
            hm=sorted(d-b for a,b,c,d,t in l['w'])[len(l['w'])//2]
            mw=[]
            for a,b,c,d,t in l['w']:
                if mw and a-mw[-1][2]<0.19*hm and a-mw[-1][2]>-1.0 and abs((b+d)/2-(mw[-1][1]+mw[-1][3])/2)<hm*0.5:
                    p=mw[-1]; mw[-1]=[p[0],min(p[1],b),c,max(p[3],d),p[4]+t]
                else: mw.append([a,b,c,d,t])
            ws=[dict(x0=a,y0=b,x1=c,y1=d,t=t,b=bicim(t)) for a,b,c,d,t in mw]
            segs.append(ws)
        if egit:
            for ws in segs:
                iy=[w for w in ws if w['b']=='i' and len(cekirdek(w['t']))>=3]
                if len(iy)>=6 and not any(w['b']=='k' for w in ws):
                    for w in iy: M.ogren(cekirdek(w['t']))
            continue
        out.append(sayfa(v,no,W,H,segs,M,yaz))
    return M if egit else out
ESIK=-3.3
def sayfa(v,no,W,H,segs,M,yaz):
    hs=[w['y1']-w['y0'] for ws in segs for w in ws if w['b']=='i' and len(w['t'])>3]
    if not hs: return dict(n=no,rows=[],imgs=[],W=W,H=H)
    body=float(np.median(hs))
    # 1) kelime düzeyi: iyi / çöp
    kotuy=[(w['y0']+w['y1'])/2 for ws in segs for w in ws if w['b']=='k']
    for ws in segs:
        for w in ws:
            c=cekirdek(w['t'])
            if w['b']=='i':
                if c.isalpha() or "'" in c or '’' in c or '-' in c:
                    p=M.puan(c) if any(ch.isalpha() for ch in c) else 0
                    w['p']=p
                    if len(c)==1 and c not in 'oOaAeE' : w['b']='z'      # tek harf: zayıf
                    elif p<ESIK: w['b']='z'
                h=w['y1']-w['y0']
                if h<body*0.6 or h>body*1.55: w['b']='z' if w['b']=='i' else w['b']
        n=len(ws); iyi=sum(1 for w in ws if w['b']=='i' and len(cekirdek(w['t']))>=3)
        kotu=sum(1 for w in ws if w['b']=='k'); zay=sum(1 for w in ws if w['b']=='z')
        tirnak='"“”«»'
        yc=sum((w['y0']+w['y1'])/2 for w in ws)/len(ws)
        temiz_hiza=not any(abs(yc-k)<body*0.6 for k in kotuy)
        if temiz_hiza and not any(w['b']=='k' for w in ws) and any(w['b'] in 'iz' and len(cekirdek(w['t']))>=4 and w.get('p',0)>-4.4 and body*0.8<w['y1']-w['y0']<body*1.4 for w in ws):
            for w in ws:
                if w['b']=='z': w['b']='i'
        for w in ws:
            t=w['t'].rstrip('.,;:')
            if w['b'] in 'iz' and len(t)>2 and t[0] in tirnak and t[-1] in tirnak and len(cekirdek(t))<=7 and M.kel[anahtar(cekirdek(t))]<2 and not R_SAYI.match(cekirdek(t)): w['b']='k'
        for w in ws:
            if w['b']=='z' and len(w['t'])>2 and w['t'][0] in tirnak and w['t'].rstrip('.,;:')[-1] in tirnak: w['b']='k'
        kotu=sum(1 for w in ws if w['b']=='k'); zay=sum(1 for w in ws if w['b']=='z')
        if iyi==0 and not any(w['b']=='i' for w in ws): cop=True
        elif iyi==0 and (kotu+zay)>0: cop=True
        elif kotu and iyi/(n) <0.34: cop=True
        elif iyi<=1 and kotu+zay>=2*iyi+1: cop=True
        else: cop=False
        if cop:
            for w in ws: w['b']='k'
        else:
            # satır içi: kötülerin komşusu zayıflar da kötü; yalnız kalan zayıflar iyi sayılır
            degisti=True
            while degisti:
                degisti=False
                for i,w in enumerate(ws):
                    if w['b']=='z':
                        kom=[ws[j]['b'] for j in (i-1,i+1) if 0<=j<n]
                        if 'k' in kom: w['b']='k'; degisti=True
            for i,w in enumerate(ws):
                if w['b']=='z': w['b']='i'
                if w['b']=='n':
                    kom=[ws[j]['b'] for j in (i-1,i+1) if 0<=j<n]
                    w['b']='k' if kom and all(k=='k' for k in kom) else 'i'
    words=[w for ws in segs for w in ws if w['b']=='i']
    # 2) satırlar
    words.sort(key=lambda w:((w['y0']+w['y1'])/2,w['x0']))
    rows=[]
    for w in words:
        yc=(w['y0']+w['y1'])/2
        for r in reversed(rows[-3:]):
            if abs(yc-r['yc'])<body*0.45: r['w'].append(w); break
        else: rows.append(dict(yc=yc,w=[w]))
    for r in rows:
        r['w'].sort(key=lambda w:w['x0'])
        r['x0']=r['w'][0]['x0']; r['x1']=r['w'][-1]['x1']
        hh=sorted(w['y1']-w['y0'] for w in r['w']); r['h']=hh[len(hh)//2]
        r['y0']=float(np.median([w['y0'] for w in r['w']])); r['y1']=r['y0']+r['h']
    rows.sort(key=lambda r:r['y0'])
    # yalnız 1-2 kısa kelimeden oluşan ve sayfa numarası olmayan şüpheli satırlar kalsın; sayfa no ayır
    sayfano=None
    for r in list(rows):
        t=' '.join(w['t'] for w in r['w'])
        if re.fullmatch(r'\d{1,3}',t) and (r['y0']>H*0.86 or r['y1']<H*0.1) and 0.3*W<(r['x0']+r['x1'])/2<0.7*W:
            sayfano=int(t); rows.remove(r)
    rows=[r for r in rows if any(len(cekirdek(w['t']))>=3 and any(ch.isalpha() for ch in w['t']) for w in r['w'])]
    res=dict(n=no,W=W,H=H,body=body,pn=sayfano,rows=[],imgs=[])
    if not rows: 
        return res
    full=[r for r in rows if r['x1']-r['x0']>W*0.6]
    colL=float(np.percentile([r['x0'] for r in (full or rows)],10)); colR=float(np.percentile([r['x1'] for r in (full or rows)],90))
    res['colL']=colL; res['colR']=colR
    # 3) raster
    im=np.asarray(Image.open(f'img/{v}-{no:03d}.png').convert('L'))<150
    S=im.shape[1]/W
    def kirp(x0,y0,x1,y1,tur,minw=5,oz=None):
        X0,Y0,X1,Y1=[int(round(a*S)) for a in (x0,y0,x1,y1)]
        X0=max(X0,0);Y0=max(Y0,0);X1=min(X1,im.shape[1]);Y1=min(Y1,im.shape[0])
        if X1-X0<4 or Y1-Y0<4: return None
        a=im[Y0:Y1,X0:X1]
        if oz:
            O0,O1=int(round(oz[0]*S)),int(round(oz[1]*S))
            if im[O0:O1,X0:X1].sum()<25: return None
        a=a.copy()
        # yatay cetvel çizgilerini sil (dipnot ayracı vb.)
        rs=a.sum(1); genis=np.where(rs>0.55*a.shape[1])[0]
        if len(genis) and len(genis)<=6 and a.shape[1]>60: a[genis,:]=False
        # üst/alt kenardaki ince kırıntı bantlarını at
        def bantlar(m):
            rr=np.where(m.sum(1)>0)[0]; B=[]
            for y in rr:
                if B and y-B[-1][1]<=2: B[-1][1]=y
                else: B.append([y,y])
            return B
        for _ in range(2):
            B=bantlar(a)
            if len(B)>=2:
                if B[-1][1]-B[-1][0]<8 and B[-1][1]>=a.shape[0]-4: a[B[-1][0]:B[-1][1]+1,:]=False
                if B[0][1]-B[0][0]<8 and B[0][0]<=3: a[B[0][0]:B[0][1]+1,:]=False
        ys=np.where(a.sum(1)>0)[0]; xs=np.where(a.sum(0)>0)[0]
        if len(ys)==0: return None
        a2=a[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]
        hh,ww=a2.shape
        if a2.sum()<40 or hh<body*S*0.45 or ww<minw*S: return None
        if hh<6 or (tur=='b' and hh<body*S*0.9): return None
        idn=f'{v}-{no:03d}-{len(res["imgs"])}'
        if yaz:
            pad=3
            b=np.pad(a2,pad)
            Image.fromarray((~b).astype(np.uint8)*255).convert('1').save(f'crop/{v}/{idn}.png',optimize=True)
        res['imgs'].append(dict(id=idn,w=int(ww),h=int(hh),tur=tur))
        return idn
    ustsinir=min(r['y0'] for r in rows)
    onceki_y1=max(0, H*0.045)
    N=len(rows)
    for i,r in enumerate(rows):
        # dikey boşluk -> blok görsel
        gap0=onceki_y1; gap1=r['y0']
        blok=None
        if gap1-gap0>body*1.15:
            blok=kirp(colL-6,gap0+1.0,colR+6,gap1-1.0,'b',minw=10)
        # satır içi boşluklar
        ust=max(onceki_y1+0.5, r['y0']-body*0.75) if not blok else r['y0']-1.5
        alt=min((rows[i+1]['y0']-0.5) if i+1<N else H, r['y1']+body*0.7)
        if i+1<N and rows[i+1]['y0']-r['y1']>body*1.15: alt=r['y1']+1.5
        parca=[]; x=colL-4; ws=r['w']
        for k,w in enumerate(ws+[None]):
            nx=w['x0'] if w else colR+4
            esik=body*1.7 if (k>0 and w) else body*2.2
            dipno=(k==1 and r['h']<body*0.9 and re.fullmatch(r'\d{1,3}',ws[0]['t'] or ''))
            if nx-x>esik and not dipno:
                g=kirp(x+1.5,ust,nx-1.5,alt,'i',minw=4,oz=(r['y0'],r['y1']))
                if g: parca.append(('g',g))
            if w: parca.append(('t',w['t'],round(w['y1']-w['y0'],1))); x=w['x1']
        res['rows'].append(dict(x0=round(r['x0'],1),x1=round(r['x1'],1),y0=round(r['y0'],1),y1=round(r['y1'],1),h=round(r['h'],1),blok=blok,p=parca))
        onceki_y1=r['y1']
    # sayfa sonu boşluğu
    if H*0.93-onceki_y1>body*1.15:
        g=kirp(colL-6,onceki_y1+1.0,colR+6,H*0.93,'b',minw=10)
        if g: res['son']=g
    return res
if __name__=='__main__':
    M=Uclu()
    for v in ('01','02','03','04'):
        m=cilt(v); 
        for k,c in m.c3.items(): M.c3[k]+=c
        for k,c in m.c2.items(): M.c2[k]+=c
        for k,c in m.kel.items(): M.kel[k]+=c
    import pickle; pickle.dump((M.c3,M.c2,M.kel),open('model.pkl','wb'))
    for w in 'Ltli iâjUs rivâyet temizlenir Maamafıh ahn zanm et AÜİ ji-i müteşekkildir Hanbelîler Ukaylî Zenûb Lı Ui JIİ'.split(): print(w,bicim(w),round(M.puan(cekirdek(w)),2))
