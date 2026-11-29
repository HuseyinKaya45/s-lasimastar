# -*- coding: utf-8 -*-
"""ara/V.json -> doc/V.json: paragraflar, dipnotlar, başlıklar (Hak Dini Kur'an Dili)"""
import json,re,sys,statistics,os
def cilt(v):
    S=json.load(open(f'../ara/{v}.json',encoding='utf8'))
    vb=statistics.median([s['body'] for s in S if s.get('rows') and len(s['rows'])>15])
    B=[];acik=None;AR=[]
    def kapat():
        nonlocal acik
        if acik: B.append(acik); acik=None
    def ekle(a,b):
        if not a: return b
        m=re.search(r'([^\s\x01-\x07]+)-$',a)
        if m:
            ilk=b.split(' ',1)[0]
            ic=re.sub(r'[\x06][^\x07]*\x07','',ilk)
            # izafet / el- takısı gibi gerçek tireler korunur
            if re.fullmatch(r"[iıuüİ][.,;:!?)”’]*",ic) or (ic[:1].isupper()) or re.search(r"(^|[\s(“‘])(el|er|es|eş|et|ed|ez|en|ve’l|bi’l|fi’l|li’l|’l|’r|’s|’ş|’t|’d|’z|’n)$",m.group(1),re.I) or re.search(r"[’'](l|r|s|ş|t|d|z|n)$",m.group(1)):
                return a+b
            return a[:-1]+b
        return a+' '+b
    for s in S:
        no=s['n']; pn=no
        if s.get('tip')=='ar':
            for g in s['segs']: AR.append(dict(g,s=no,sira=len(B)+(1 if acik else 0)))
            continue
        rows=s.get('rows',[])
        if not rows:
            if s.get('son'): kapat(); B.append(dict(t='g',id=s['son'],s=pn))
            continue
        colL,colR=s['colL'],s['colR']
        tur={g['id']:g['tur'] for g in s['imgs']}
        def gorsel(i):
            kapat()
            if tur.get(i)=='f': B.append(dict(t='d',no=None,x='\x01'+i+'\x02',s=pn))
            else: B.append(dict(t='g',id=i,s=pn))
        def dipg(i): B.append(dict(t='d',no=None,x='\x01'+i+'\x02',s=pn))
        k=len(rows)
        while k>0 and rows[k-1]['h']<vb*0.8: k-=1
        govde,fn=rows[:k],rows[k:]
        ilk=True
        for r in govde:
            par=[]
            for p in r['p']:
                if p[0]=='g': par.append('\x01'+p[1]+'\x02')
                else:
                    t=re.sub(r'[\x00-\x1f]','‘',p[1])
                    if re.fullmatch(r'\d{1,2}',t) and p[2]<vb*0.75: par.append('\x06'+t+'\x07')
                    elif re.fullmatch(r'\[\d{1,4}\]',t): par.append('\x08'+t[1:-1]+'\x09')
                    else: par.append(t)
            t=' '.join(par); t=re.sub(r' (\x06\d+\x07)',r'\1',t)
            girinti=r['x0']-colL; sag=colR-r['x1']
            orta=girinti>26 and sag>26 and abs(girinti-sag)<34
            meal=r['h']>vb*1.035 and r['h']<vb*1.085 and not orta
            if r['blok']: gorsel(r['blok'])
            if r.get('blok2'): kapat(); dipg(r['blok2'])
            yeni=bool(r['blok']) or girinti>7 and not (acik and acik.get('orta') and orta)
            if acik and acik.get('meal') and meal and orta and not r['blok']: yeni=False
            if acik and not yeni and ilk:
                if acik.get('orta') or (re.search(r'[.!?:»”"]\s*$',acik['x']) and girinti>3): yeni=True
            if acik and bool(acik.get('orta'))!=orta and not (acik.get('meal') and meal): yeni=True
            if acik and acik.get('meal') and meal and orta and not r['blok']: yeni=False; orta=False
            if acik and acik.get('kisa') and not ilk and not (acik.get('meal') and meal): yeni=True
            if yeni or not acik:
                kapat(); acik=dict(t='p',x=t,s=pn,orta=orta,meal=meal)
            else:
                if ilk: acik['x']=acik['x']+('\x05%d\x04'%pn if acik['x'].endswith('-') else ' \x03%d\x04'%pn)
                if acik['x'].endswith('\x04'):
                    m=re.match(r'^(.*)(\x05\d+\x04)$',acik['x'],re.S)
                    if m: acik['x']=ekle(m.group(1),t.split(' ',1)[0])+' \x03'+m.group(2)[1:-1]+'\x04 '+(t.split(' ',1)[1] if ' ' in t else '')
                    else: acik['x']=acik['x']+' '+t
                else: acik['x']=ekle(acik['x'],t)
            acik['kisa']=sag>40 and not orta
            ilk=False
        if s.get('son') and not fn: gorsel(s['son'])
        d=None
        for r in fn:
            if r['blok'] and d is None: gorsel(r['blok'])
            elif r['blok']:
                B.append(d); d=None; dipg(r['blok'])
            if r.get('blok2'):
                if d: B.append(d); d=None
                dipg(r['blok2'])
            t=' '.join(('\x01'+p[1]+'\x02') if p[0]=='g' else re.sub(r'[\x00-\x1f]','‘',p[1]) for p in r['p'])
            m=re.match(r'^(\d{1,2})\s+(.*)$',t)
            if m:
                if d: B.append(d)
                d=dict(t='d',no=int(m.group(1)),x=m.group(2),s=pn)
            elif d is None:
                for b in reversed(B[-30:]):
                    if b['t']=='d': b['x']=ekle(b['x'],t); break
                else: d=dict(t='d',no=None,x=t,s=pn)
            else: d['x']=ekle(d['x'],t)
        if d: B.append(d)
        if s.get('son2'): dipg(s['son2'])
        if s.get('son') and fn: dipg(s['son']) if tur.get(s['son'])=='f' else None
    kapat()
    for b in B:
        b.pop('kisa',None)
        if b['t']=='p':
            x=b['x']; duz=re.sub(r'[\x01-\x09][^\x02\x04\x07\x09]*[\x02\x04\x07\x09]','',x).strip()
            if b.pop('orta',False):
                b['t']='h'
            if not b.pop('meal',False): pass
            else: b['m']=1
    os.makedirs('../doc',exist_ok=True)
    json.dump(dict(B=B,AR=AR),open(f'../doc/{v}.json','w',encoding='utf8'),ensure_ascii=False)
    import collections
    print(v,dict(collections.Counter(b['t'] for b in B)),'âyet satırı',sum(1 for b in B if b.get('m')),'arapça parça',dict(collections.Counter(a['k'] for a in AR)))
    return B
if __name__=='__main__':
    for v in sys.argv[1:]: cilt(v)
