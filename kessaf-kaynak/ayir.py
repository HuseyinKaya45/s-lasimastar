# -*- coding: utf-8 -*-
"""Sayfa -> metin satırları + Arapça/şekil kırpıntıları. Çıktı: ara/VV.json, crop/VV/*.png"""
import re,sys,json,math,os,collections
import numpy as np
from PIL import Image
sys.path.insert(0,'.')
import oku
def sayfalar(v):
    import re as _r,html as _h
    s=open(f'../bb/{v}.html',encoding='utf8').read()
    for i,pg in enumerate(_r.split(r'<page ',s)[1:],1):
        m=_r.match(r'width="([\d.]+)" height="([\d.]+)"',pg)
        L=[]
        for ln in _r.findall(r'<line [^>]*>(.*?)</line>',pg,_r.S):
            ws=[(float(a),float(b),float(c),float(d),_h.unescape(t)) for a,b,c,d,t in oku.W.findall(ln)]
            if ws: L.append({'w':ws})
        yield i,float(m.group(1)),float(m.group(2)),L
HARF='A-Za-zÇĞİÖŞÜçğıöşüâîûÂÎÛêôÊÔ'
SESLI=set('aeıioöuüâîûêôAEIİOÖUÜÂÎÛÊÔ')
KENAR='“”«»()[]{},.;:!?\'’‘`´"-–—…·'
R_SAYI=re.compile(r"^/?\d+([/.,\-:]\d+)*/?(['’‘]?[a-zçğıöşü]{1,6})?$")
R_KEL=re.compile(rf"^[{HARF}]+((['’‘]?-|['’‘])[{HARF}]+)*['’‘]?$")
R_KIS=re.compile(r"^([A-Za-zÇŞİıçş]{1,3}\.)+[A-Za-z]{0,3}\.?$")
R_KIS2=re.compile(r"^[“\"«(]*\(?([A-Za-zÇŞİıçş]{1,3} ?\.){2,}[A-Za-z]?\)?['’‘]?[a-zçğıöşü]{0,7}[”\"».,;:!?)]*$")
def cekirdek(t): return t.replace('\xad','').strip(KENAR)
R_AR=re.compile(r'[\u0590-\u08FF\uFB1D-\uFDFF\uFE70-\uFEFF\u0300-\u036F\uE000-\uF8FF\uFFFD]')
def bicim(t):
    if R_AR.search(t): return 'k'
    c=cekirdek(t)
    if not c: return 'n'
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
    os.makedirs(f'../crop/{v}',exist_ok=True)
    out=[]
    for no,W,H,L in sayfalar(v):
        if sadece and no not in sadece: continue
        tum=[t for l in L for *_,t in l['w']]
        arn=sum(1 for t in tum if R_AR.search(t)); 
        if len(tum)>25 and arn>0.55*len(tum):
            out.append(arsayfa(v,no,W,H,L,yaz)); continue
        segs=[]
        for l in L:
            if len(l['w'])==1:
                a,b,c,d,t=l['w'][0]
                if re.fullmatch(r'\d{1,2}',t) and int(t)%5==0 and (c<0.15*W or a>0.85*W): continue
            mw=l['w']
            ws=[dict(x0=a,y0=b,x1=c,y1=d,t=t,b=bicim(t)) for a,b,c,d,t in mw]
            segs.append(ws)
        if False:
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
    for ws in segs:
        n=len(ws)
        if not any(w['b']=='i' for w in ws):
            for w in ws: w['b']='k'
            continue
        for i,w in enumerate(ws):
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
    sayfano=None; ustbilgi=0
    for r in list(rows):
        t=' '.join(w['t'] for w in r['w'])
        if r['y1']<H*0.085 and (re.search(r'Keşşâf Tefsiri|SÛRESİ',t) or re.fullmatch(r'\d{1,4}',t) or re.fullmatch(r'\d{1,4}\s+\S.*|.*\S\s+\d{1,4}',t)):
            m=re.search(r'\d{1,4}',t); sayfano=int(m.group(0)) if m else None; rows.remove(r); ustbilgi=max(ustbilgi,r['y1']+1.5)
    rows=[r for r in rows if any(any(ch.isalnum() for ch in w['t']) for w in r['w'])]
    res=dict(n=no,W=W,H=H,body=body,pn=sayfano,rows=[],imgs=[])
    if not rows: 
        return res
    full=[r for r in rows if r['x1']-r['x0']>W*0.6]
    colL=float(np.percentile([r['x0'] for r in (full or rows)],10)); colR=float(np.percentile([r['x1'] for r in (full or rows)],90))
    res['colL']=colL; res['colR']=colR
    # 3) raster
    import glob as _g
    yol=(_g.glob(f'../img/{v}-{no:03d}.png')+_g.glob(f'../img/{v}-{no:04d}.png'))[0]
    im=np.asarray(Image.open(yol).convert('L'))<150
    S=im.shape[1]/W
    cizgi_ref=[None]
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
        if cizgi_ref[0] is not None and y0>=cizgi_ref[0]-3 and tur=='b': tur='f'
        idn=f'{v}-{no:04d}-{len(res["imgs"])}'
        if yaz:
            pad=3
            b=np.pad(a2,pad)
            Image.fromarray((~b).astype(np.uint8)*255).convert('1').save(f'../crop/{v}/{idn}.png',optimize=True)
        res['imgs'].append(dict(id=idn,w=int(ww),h=int(hh),tur=tur))
        return idn
    ustsinir=min(r['y0'] for r in rows)
    onceki_y1=max(H*0.045, ustbilgi)
    # dipnot ayracı (kısa yatay çizgi)
    cizgi=None
    xL=max(0,int((colL-3)*S)); gen=int(0.12*im.shape[1])
    bant=im[:,xL:xL+gen].mean(1)
    for y in range(int(im.shape[0]*0.12),int(im.shape[0]*0.95)):
        if bant[y]>0.9 and bant[max(0,y-7):y-3].max()<0.08 and im[y,xL+gen+int(0.25*im.shape[1]):].mean()<0.02:
            cizgi=y/S; break
    res['cizgi']=cizgi; cizgi_ref[0]=cizgi
    N=len(rows)
    for i,r in enumerate(rows):
        # dikey boşluk -> blok görsel
        gap0=onceki_y1; gap1=r['y0']
        blok=None; r_alt=None
        if gap1-gap0>body*1.15:
            if cizgi is not None and gap0+2<cizgi<gap1-2:
                ust_b=kirp(colL-6,gap0+1.0,colR+6,cizgi-1.5,'b',minw=10) if cizgi-gap0>body*1.15 else None
                alt_b=kirp(colL-6,cizgi+1.5,colR+6,gap1-1.0,'b',minw=10) if gap1-cizgi>body*0.9 else None
                blok=ust_b; r_alt=alt_b
            else:
                blok=kirp(colL-6,gap0+1.0,colR+6,gap1-1.0,'b',minw=10); r_alt=None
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
        res['rows'].append(dict(x0=round(r['x0'],1),x1=round(r['x1'],1),y0=round(r['y0'],1),y1=round(r['y1'],1),h=round(r['h'],1),blok=blok,blok2=r_alt,p=parca))
        onceki_y1=r['y1']
    # sayfa sonu boşluğu
    if H*0.93-onceki_y1>body*1.15:
        if cizgi is not None and onceki_y1+2<cizgi<H*0.93:
            g=kirp(colL-6,onceki_y1+1.0,colR+6,cizgi-1.5,'b',minw=10) if cizgi-onceki_y1>body*1.15 else None
            g2=kirp(colL-6,cizgi+1.5,colR+6,H*0.93,'b',minw=10)
            if g2: res['son2']=g2
        else: g=kirp(colL-6,onceki_y1+1.0,colR+6,H*0.93,'b',minw=10)
        if g: res['son']=g
    return res
AD=str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789')
def arsayfa(v,no,W,H,L,yaz):
    """Arapça sayfa: paragraf numaralarına göre parçalara ayır ve kes"""
    import glob as _g
    res=dict(n=no,W=W,H=H,tip='ar',segs=[],imgs=[],rows=[])
    tok=[]
    for l in L:
        ws=l['w']
        if len(ws)==1 and re.fullmatch(r'[٠-٩0-9]{1,4}',ws[0][4]) : 
            # kenar satır numarası ya da sayfa numarası
            if ws[0][3]<H*0.085: res['pn']=int(ws[0][4].translate(AD))
            continue
        for a,b,c,d,t in ws: tok.append((a,b,c,d,t))
    ust=[t for t in tok if t[3]<H*0.085]
    for t in ust:
        m=re.fullmatch(r'\d{1,4}',t[4])
        if m: res['pn']=int(t[4])
    govde=[t for t in tok if t[3]>=H*0.085 and t[1]<H*0.95]
    if not govde: return res
    top=max([t[3] for t in ust],default=H*0.05)+2
    colL=min(t[0] for t in govde); colR=max(t[2] for t in govde)
    yol=(_g.glob(f'../img/{v}-{no:03d}.png')+_g.glob(f'../img/{v}-{no:04d}.png'))[0]
    im=np.asarray(Image.open(yol).convert('L'))<150
    S=im.shape[1]/W
    # dipnot ayracı: ince, uzun yatay çizgi
    alt=max(t[3] for t in govde)+7
    y0p=int(top*S)+8
    rs=im[:, :].sum(1)
    for y in range(int(im.shape[0]*0.2),min(im.shape[0]-8,int(alt*S))):
        if rs[y]>=0.09*im.shape[1] and rs[y-5:y-2].max()<=2:
            r=im[y]; d=np.diff(np.concatenate(([0],r.astype(np.int8),[0]))); a0=np.where(d==1)[0]; a1=np.where(d==-1)[0]
            if len(a0) and (a1-a0).max()>=0.09*im.shape[1] and rs[y+4:y+7].max()<0.5*rs[y]:
                alt=y/S-1; break
    # işaretler
    M=[]
    for l in L:
        ws=l['w']
        for i,(a,b,c,d,t) in enumerate(ws):
            if re.fullmatch(r'[٠-٩]{1,4}',t) and i>0 and i+1<len(ws) and ws[i-1][4].endswith('[') and ws[i+1][4].startswith(']'):
                if ws[i+1][2]>colR-45 and b>top and b<alt: M.append(('p',int(t.translate(AD)),min(b,ws[i-1][1])))
            elif '﴿' in t and re.search(r'-[٠-٩]+$',t) and c>colR-45 and top<b<alt:
                M.append(('v',0,b))
    M.sort(key=lambda m:m[2])
    def kes(ya,yb,tur,num):
        X0,X1=int((colL-5)*S),int((colR+5)*S); Y0,Y1=max(0,int(ya*S)),min(im.shape[0],int(yb*S))
        if Y1-Y0<8: return
        a=im[Y0:Y1,max(0,X0):X1]
        ys=np.where(a.sum(1)>0)[0]; xs=np.where(a.sum(0)>0)[0]
        if len(ys)==0 or a.sum()<60: return
        a=a[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]
        if a.shape[0]<10: return
        idn=f'{v}-{no:04d}-a{len(res["segs"])}'
        w=max(1,round(a.shape[1]*0.72)); h=max(1,round(a.shape[0]*0.72))
        if yaz:
            os.makedirs(f'../crop/{v}',exist_ok=True)
            Image.fromarray((~a).astype(np.uint8)*255).resize((w,h),Image.LANCZOS).point(lambda q:255 if q>165 else 0).convert('1').save(f'../crop/{v}/{idn}.png',optimize=True)
        res['segs'].append(dict(k=tur,no=num,id=idn,w=w,h=h,dip=bool(yb>=alt-2),bas=bool(ya<=top+1)))
    if M and M[0][2]-7-top>6: kes(top,M[0][2]-6,'c',0)
    if not M: kes(top,alt,'c',0)
    for i,(tur,num,y) in enumerate(M):
        yb=M[i+1][2]-6 if i+1<len(M) else alt
        kes(y-7,yb,tur,num)
    return res
if __name__=='__main__':
    v=sys.argv[1]; sadece={int(x) for x in sys.argv[2:]} or None
    out=cilt(v,Uclu(),sadece=sadece,yaz=not sadece or True)
    if sadece:
        for s_ in out:
            print('=== cilt',v,'sayfa',s_['n'],'pn',s_.get('pn'),'body',round(s_.get('body',0),1))
            if s_.get('tip')=='ar': print('  ARAPÇA',[(g['k'],g['no'],g['w'],g['h']) for g in s_['segs']]); continue
            for r in s_['rows']:
                if r['blok']: print('   [BLOK %s]'%r['blok'])
                print(f"{r['x0']:5.0f} h{r['h']:4.1f} | "+' '.join(p[1] if p[0]=='t' else '⟦'+p[1]+'⟧' for p in r['p']))
            if s_.get('son'): print('   [SON BLOK %s]'%s_['son'])
    else:
        os.makedirs('../ara',exist_ok=True)
        json.dump(out,open(f'../ara/{v}.json','w'),ensure_ascii=False)
        print(v,len(out),sum(len(x['imgs']) for x in out),'arapça sayfa',sum(1 for x in out if x.get('tip')=='ar'),'parça',sum(len(x.get('segs',[])) for x in out))
