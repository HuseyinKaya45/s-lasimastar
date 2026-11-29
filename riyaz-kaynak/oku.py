# -*- coding: utf-8 -*-
"""Riyâzü's-sâlihîn (Kandemir vd.) PDF'leri -> doc.json : paragraflar (stil), görseller"""
import pymupdf,json,re,sys,os,base64,hashlib
def cilt(v,G):
    d=pymupdf.open(f'../pdf/{v}.pdf'); B=[]
    acik=None
    def kapat():
        nonlocal acik
        if acik and acik['x'].strip(): acik['x']=re.sub(r'\s+',' ',acik['x']).strip(); B.append(acik)
        acik=None
    for pn in range(len(d)):
        p=d[pn]; W=p.rect.width
        ogeler=[]
        for b in p.get_text('dict')['blocks']:
            if b['type']==1:
                x0,y0,x1,y1=b['bbox']
                if x1-x0<40 or y1-y0<8: continue
                ogeler.append((y0,'g',b))
            else:
                for l in b['lines']:
                    sp=[s for s in l['spans'] if s['text'].strip()]
                    if not sp: continue
                    ogeler.append((l['bbox'][1],'t',l))
        ogeler.sort(key=lambda t:t[0])
        # aynı satırdaki parçaları birleştir
        sat=[]
        for y,k,o in ogeler:
            if k=='t' and sat and sat[-1][1]=='t' and abs(sat[-1][0]-y)<4:
                sat[-1][2].append(o)
            else: sat.append([y,k,[o] if k=='t' else o])
        for y,k,o in sat:
            if k=='g':
                kapat()
                try:
                    data=o['image']; ext=o.get('ext','jpeg')
                except Exception: continue
                h=hashlib.md5(data).hexdigest()[:12]
                if h not in G: G[h]=[base64.b64encode(data).decode(),o['width'],o['height'],ext]
                if B and B[-1]['t']=='g' and B[-1]['s']==(v,pn+1) or (B and B[-1]['t']=='g'): B[-1]['ids'].append(h)
                else: B.append(dict(t='g',ids=[h],s=(v,pn+1)))
                continue
            ls=sorted(o,key=lambda l:l['bbox'][0])
            x0=ls[0]['bbox'][0]; x1=max(l['bbox'][2] for l in ls)
            spans=[s for l in ls for s in l['spans']]
            boy=max(s['size'] for s in spans if s['text'].strip())
            # biçimli metin: \x10 kalın aç, \x11 kapa, \x12 italik aç, \x13 kapa
            t='';harf=0;kal=0;ita=0
            for s in spans:
                tx=s['text']
                if not tx: continue
                n=len(tx.strip()); harf+=n
                b_=bool(s['flags']&16); i_=bool(s['flags']&2)
                if b_: kal+=n
                if i_: ita+=n
                t+=('\x10' if b_ else '')+('\x12' if i_ and not b_ else '')+tx+('\x13' if i_ and not b_ else '')+('\x11' if b_ else '')
            t=t.replace('\x11\x10','').replace('\x13\x12','')
            stil='b' if kal>0.8*harf else ('i' if ita>0.8*harf else 'n')
            if stil in 'bi': t=re.sub(r'[\x10-\x13]','',t)
            tur='h1' if boy>=21 else ('h2' if boy>=17.5 else 'p')
            sag=x0>W*0.42 and tur=='p'
            gir=x0>82
            yeni=(acik is None or acik['tur']!=tur or acik['stil']!=stil or gir or sag!=acik.get('sag',False) or tur!='p' and False)
            if tur!='p' and acik is not None and acik['tur']==tur and acik['stil']==stil: yeni=False
            if yeni:
                kapat(); acik=dict(t='p',tur=tur,stil=stil,x=t,s=(v,pn+1),sag=sag)
            else: acik['x']+=' '+t
    kapat()
    return B
if __name__=='__main__':
    G={}; T=[]
    for v in range(1,9):
        B=cilt(v,G); T+=B
        print(v,len(B),sum(1 for b in B if b['t']=='g'))
    json.dump(T,open('../doc.json','w',encoding='utf8'),ensure_ascii=False)
    json.dump(G,open('../gorsel_ham.json','w'))
    print(len(T),len(G),sum(len(g[0]) for g in G.values()))
