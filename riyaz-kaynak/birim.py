# -*- coding: utf-8 -*-
"""doc.json (+ Şâmile hadis.json) -> veri.json, gorsel.json (Riyâzü's-sâlihîn)"""
import json,re,os,sys,collections
T=json.load(open('../doc.json',encoding='utf8')); GH=json.load(open('../gorsel_ham.json'))
H=json.load(open('../hadis.json',encoding='utf8')) if os.path.exists('../hadis.json') else {}
import glob
ES=[]
for f in sorted(glob.glob('../es2/*.txt')):
    for l in open(f,encoding='utf8'):
        a=l.strip().split('|')
        if len(a)==2 and a[0].isdigit(): ES.append((int(a[0]),None if a[1]=='-' else int(a[1])))
ES.sort()
ELLE={112:113,1133:1135,1284:1287,1859:1863}
AT=collections.defaultdict(list); _son=None
for sam,tr in ES:
    if tr is None and sam in ELLE: tr=ELLE[sam]
    if tr is not None: AT[tr].append((sam,0)); _son=tr
    elif _son is not None: AT[_son].append((sam,1))
def duz(x): return re.sub(r'[\x10-\x13]','',x).strip()
V=[]; son=0; kul=set()
for v in range(1,8):
    B=[b for b in T if b['s'][0]==v]
    U=[];cur=None
    def yeni(k,**kw):
        global cur
        cur=dict(k=k,b=[],**kw); U.append(cur); return cur
    yeni('b',x=f'{v}. cilt başı',s=1)
    mod=None
    for i,b in enumerate(B):
        if b['t']=='g':
            # sonraki paragraf hadis başlangıcı mı?
            nx=B[i+1] if i+1<len(B) else None
            mh=nx and nx['t']=='p' and re.match(r'^\x10([lI\d]\d{0,3})\.?\s*\x11\.?\s*\S',nx['x']) 
            if not mh and nx and nx['t']=='p':
                m2=re.match(r'^\x10?(\d{1,4})\.\s*\x11?\s*\S',nx['x'])
                if m2 and son<int(m2.group(1))<=son+2 and son>0: mh=m2; nx['x']='\x10'+m2.group(1)+'.\x11 '+re.sub(r'^\x10?\d{1,4}\.\s*\x11?\s*','',nx['x'])
            if mh and son<int(mh.group(1).replace('l','1').replace('I','1'))<=son+40:
                n=int(mh.group(1).replace('l','1').replace('I','1')); yeni('h',n=n,s=b['s'][1]); cur['g0']=b['ids']; son=n; continue
            cur['b'].append(['g',b['s'][1],b['ids']]); kul.update(b['ids']); continue
        x=b['x']; d=duz(x); tur=b['tur']
        if tur=='h1':
            yeni('b',x=d,s=b['s'][1]); mod=None; cur['b'].append(['h',b['s'][1],d,1]); continue
        if tur=='h2':
            if re.fullmatch(r'Had[iî]s(ler)?:?',d): mod='h'
            elif re.fullmatch(r'Âyet(ler)?:?',d): mod='a'
            cur['b'].append(['h',b['s'][1],d]); continue
        m=re.match(r'^\x10([lI\d]\d{0,3})\.?\s*\x11\.?\s*',x)
        if m and son>0 and int(m.group(1).replace('l','1').replace('I','1'))==son+1 and i>0 and B[i-1]['t']!='g' and not (cur['k']=='h' and cur.get('n')==int(m.group(1).replace('l','1').replace('I','1'))):
            n=int(m.group(1).replace('l','1').replace('I','1')); yeni('h',n=n,s=b['s'][1]); son=n
        if m and cur['k']=='h' and cur.get('n')==int(m.group(1).replace('l','1').replace('I','1')) and not cur['b']:
            x=re.sub(r'^\x10?[lI\d]\d{0,3}\.?\s*\x11?\.?\s*','',x)
        cur['b'].append(['p',b['s'][1],x,b['stil']]+([1] if b.get('sag') else []))
    U=[u for u in U if u['b']]
    for u in U:
        if u['k']=='h':
            ek=sorted(AT.get(u['n'],[]),key=lambda t:(t[1],t[0]))
            h=bool(ek) and any(e[1]==0 for e in ek)
            if h:
                u['at']='\n'.join(H[str(sm)]['x'] for sm,_ in ek); u['an']=ek[0][0]
            if not h and u.get('g0'): u['b'].insert(0,['g',u['s'],u['g0']]); kul.update(u['g0'])
            u.pop('g0',None)
    V.append(dict(c=v,u=U))
    ns=[u['n'] for u in U if u['k']=='h']
    print(v,'birim',len(U),'hadis',len(ns),ns[0] if ns else None,ns[-1] if ns else None,'Arapçası yazı',sum(1 for u in U if u.get('at')))
allns=[u['n'] for d in V for u in d['u'] if u['k']=='h']
print('toplam hadis',len(allns),'eksik',[n for n in range(1,max(allns)+1) if n not in set(allns)][:40])
json.dump(V,open('../veri.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
G={k:GH[k] for k in kul}
json.dump(G,open('../gorsel.json','w'),separators=(',',':'))
print('metin',os.path.getsize('../veri.json'),'görsel',len(G),os.path.getsize('../gorsel.json'))
