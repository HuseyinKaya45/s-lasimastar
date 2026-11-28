# -*- coding: utf-8 -*-
"""ara/VV.json -> doc/VV.json : bloklar (paragraf, görsel, dipnot), sayfa işaretleri"""
import json,re,sys,statistics
def satir_metin(r):
    out=[]
    for p in r['p']:
        if p[0]=='t': out.append(p[1])
        else: out.append('\x01'+p[1]+'\x02')
    return ' '.join(out)
def ekle(a,b):
    if not a: return b
    if a.endswith('\xad'): return a[:-1]+b
    return a+' '+b
R_HAD=re.compile(r'^(\d{1,4})\s*/\s*(\d{1,4})\b')
def cilt(v):
    S=json.load(open(f'ara/{v}.json',encoding='utf8'))
    vb=statistics.median([s['body'] for s in S if s.get('rows') and len(s['rows'])>15])
    fih=None
    for s in S:
        t=' '.join(satir_metin(r) for r in s.get('rows',[])[:4]).replace(' ','').upper()
        if s['n']>len(S)*0.6 and ('FİHRİST' in t or 'FIHRIST' in t or 'FİHRİSTİ' in t): fih=s['n']; break
    fih={'01':444,'02':521,'03':515,'04':427}[v]
    B=[]  # bloklar
    acik=None
    def kapat():
        nonlocal acik
        if acik: B.append(acik); acik=None
    for s in S:
        no=s['n']
        if fih and no>=fih: break
        rows=s.get('rows',[])
        if not rows:
            if s.get('son'): kapat(); B.append(dict(t='g',id=s['son'],s=no))
            continue
        colL,colR=s['colL'],s['colR']
        # dipnot bölgesi
        k=len(rows)
        while k>0 and rows[k-1]['h']<vb*0.875: k-=1
        # dipnot bölgesi rakamla başlamalı; değilse yukarı doğru rakamla başlayan ilk küçük satıra kadar kabul
        fn=rows[k:]; govde=rows[:k]
        if fn and not re.match(r'^\d',satir_metin(fn[0])) and len(govde)>0 and k>0:
            pass
        ilk=True
        for r in govde:
            t=satir_metin(r)
            girinti=r['x0']-colL; sag=colR-r['x1']
            orta=girinti>28 and sag>28 and abs(girinti-sag)<30
            if r['blok']:
                kapat(); B.append(dict(t='g',id=r['blok'],s=no))
            yeni = r['blok'] or girinti>7 or orta
            if acik and not yeni and ilk:
                # sayfa geçişi: önceki paragraf sürüyor mu?
                if acik.get('orta') or re.search(r'[.!?:»”"]\s*$',acik['x']) and not acik['x'].endswith('\xad'): yeni=True
            if acik and not yeni and not ilk and acik.get('kisa'): yeni=True
            if acik and acik.get('orta')!=orta and (orta or acik.get('orta')): yeni=True
            if yeni or not acik:
                kapat(); acik=dict(t='h' if orta else 'p',x=t,s=no,orta=orta)
            else:
                if ilk: acik['x']=ekle(acik['x'],'\x03%d\x04'%no) if not acik['x'].endswith('\xad') else acik['x'][:-1]+'\x05%d\x04'%no
                acik['x']=ekle(acik['x'],t) if not acik['x'].endswith('\x04') or True else acik['x']+t
            acik['kisa']= sag>40 and not orta
            ilk=False
        if s.get('son') and not fn: kapat(); B.append(dict(t='g',id=s['son'],s=no))
        # dipnotlar
        d=None
        for r in fn:
            t=satir_metin(r)
            gir=r['x0']-colL>12
            m=re.match(r'^(\d{1,3})\s*(?=\D)(.*)$',t)
            if gir or (d is None and m):
                if d: B.append(d)
                d=dict(t='d',no=int(m.group(1)) if m else None,x=m.group(2) if m else t,s=no)
            elif d is None:
                for b in reversed(B[-40:]):
                    if b['t']=='d': b['x']=ekle(b['x'],t); break
                else: d=dict(t='d',no=None,x=t,s=no)
            else: d['x']=ekle(d['x'],t)
        if d: B.append(d)
    kapat()
    for b in B:
        b.pop('orta',None); b.pop('kisa',None)
        if 'x' in b:
            x=b['x'].replace('\x04 ','\x04').replace(' \x03','\x03') if False else b['x']
            b['x']=re.sub(r'\xad','',x)
    # hadis başlangıçları
    son=0
    for b in B:
        if b['t']=='p':
            m=R_HAD.match(b['x'])
            if m: b['had']=[int(m.group(1)),int(m.group(2))]
    json.dump(dict(v=v,fih=fih,sayfa=len(S),B=B,S=[(s['n'],s.get('pn')) for s in S]),open(f'doc/{v}.json','w',encoding='utf8'),ensure_ascii=False)
    return B,fih
if __name__=='__main__':
    import os; os.makedirs('doc',exist_ok=True)
    for v in ('01','02','03','04'):
        B,fih=cilt(v)
        import collections
        c=collections.Counter(b['t'] for b in B)
        h=[b['had'] for b in B if b.get('had')]
        print(v,'fihrist',fih,dict(c),'hadis',len(h),h[:3],h[-3:])
