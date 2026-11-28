# -*- coding: utf-8 -*-
"""doc/VV.json -> son/VV.json : temiz metin, dipnot bağları, hadis numaraları, fihrist"""
import json,re,sys,os
sys.path.insert(0,'.')
import temiz
from belge import satir_metin
def baslik(x):
    T=[t for t in x.split(' ') if t]
    if T and sum(len(t) for t in T)/len(T)<3.2 and not re.search(r'[\x01-\x05]',x):
        x=temiz.bol(''.join(T))
    return temiz.temizle(x)
def fihrist(v,fih):
    from oku import sayfalar
    E=[];acc=''
    for no,W,H,L in sayfalar(v):
        if no<fih: continue
        sat=[]
        for l in L:
            hm=sorted(d-b for a,b,c,d,t in l['w'])[len(l['w'])//2]; mw=[]
            for a,b,c,d,t in l['w']:
                if mw and a-mw[-1][1]<0.19*hm: mw[-1]=[mw[-1][0]+t,c]
                else: mw.append([t,c])
            sat.append(' '.join(x[0] for x in mw))
        ust=''.join(sat[:3]).replace(' ','').upper()
        if no>fih and ('CETVEL' in ust or 'HALLERİ' in ust or 'HALLERI' in ust or 'SAHÂBENİN' in ust): break
        for t in sat:
            u=t.replace(' ','').upper()
            if 'FİHRİST' in u or 'FIHRIST' in u or re.fullmatch(r'\d{1,3}',t.strip()): continue
            m=re.search(r'\.{3,}[\s.]*((?:[\dUuIlOo][\d\s,.]*)?)$',t)
            if m:
                tt=(acc+' '+t[:m.start()]).strip(); acc=''
                pg=re.findall(r'\d+',m.group(1))
                E.append([re.sub(r'\.{2,}','',tt),int(pg[0]) if pg else None])
            else: acc=(acc+' '+t).strip()
    out=[]
    for tt,pg in E:
        tt=temiz.temizle(tt)
        m=re.match(r'^(\d{1,4})\s*/\s*(\d{1,4})(?:\s*(?:,|ve)\s*\d{1,4}\s*/\s*\d{1,4})*\s*N\s*o\s*\.?\s*[lIi1]u\.?\s*[Hh]ad[îi]s(?:ler)?\s*[:;.]?\s*(.*)$',tt)
        if m: out.append(dict(a=min(int(m.group(1)),int(m.group(2))),b=max(int(m.group(1)),int(m.group(2))),x=m.group(3).strip(),s=pg))
        else: out.append(dict(x=tt,s=pg))
    return out
R_HAD=re.compile(r'^(\d{1,4})\s*/\s*(\d{1,4})\b\s*[—–\-]?\s*')
def cilt(v,onceki):
    D=json.load(open(f'doc/{v}.json',encoding='utf8'))
    B=D['B']
    for b in B: b.pop('had',None)
    for b in B:
        if b['t']=='h': b['x']=baslik(b['x'])
        elif 'x' in b: b['x']=temiz.temizle(b['x'])
    # dipnot bağları
    dn={}
    for b in B:
        if b['t']=='d' and b['no']: dn.setdefault(b['s'],[]).append(b['no'])
    for b in B:
        if b['t'] in 'ph' and b['s'] in dn:
            for no in dn[b['s']]:
                x,k=re.subn(r'(?<=[^\W\d_])[\'’‘]?\s?%d(?=[\s.,;:)»”]|$)'%no,'\x06%d\x07'%no,b['x'],count=1) if not re.match(r'^%d\b'%no,b['x']) else (b['x'],0)
                if k: b['x']=x; dn[b['s']].remove(no)
    # hadisler
    seq=onceki; H=[]
    R_N=re.compile(r'^((?:\d\s?){1,4})/\s?((?:\d\s?){1,4})(?=\s|[«“"—–\-])\s*[—–\-]?\s*')
    for i,b in enumerate(B):
        if b['t']!='p': continue
        j=i-1
        while j>=0 and B[j]['t']=='d': j-=1
        once_g = j>=0 and B[j]['t']=='g'
        m=R_N.match(b['x'])
        rak=re.match(r'^[\d\s/]{4,14}(?=[«“"—\-–A-ZÇĞİÖŞÜ(])',b['x'])
        n=None
        if m:
            a,c=int(m.group(1).replace(' ','')),int(m.group(2).replace(' ','')); lo,hi=min(a,c),max(a,c)
            if seq < lo <= seq+(10 if once_g else 2): n,alt,son=lo,hi,m.end()
            elif once_g: n,alt,son=seq+1,None,m.end()
        elif once_g and rak and len(re.findall(r'\d',rak.group(0)))>=3 and '/' in rak.group(0)+' ' or (once_g and rak and len(re.findall(r'\d',rak.group(0)))>=4):
            ds=re.sub(r'\D','',rak.group(0)); n=None
            for c in range(seq+1,seq+13):
                if ds.endswith(str(c)) or (len(ds)>=5 and ds.endswith(str(c)[1:]) and len(str(c))>=3): n=c; break
            n=n or seq+1; alt=None; son=rak.end()
        if n is None: continue
        b['x']=b['x'][son:].lstrip()
        b['had']=[n,alt]; seq=n; H.append((n,alt,b['s']))
        if once_g: B[j]['had']=n
    F=fihrist(v,D['fih'])
    os.makedirs('son',exist_ok=True)
    json.dump(dict(v=v,B=B,F=F,fih=D['fih']),open(f'son/{v}.json','w',encoding='utf8'),ensure_ascii=False)
    fh=[f for f in F if 'a' in f]
    print(v,'hadis',len(H),H[0],H[-1],'| fihrist',len(F),'hadis-fih',len(fh),fh[0]['a'],fh[0]['b'],fh[-1]['a'],fh[-1]['b'])
    # eksik sıra
    ns=[h[0] for h in H]; eks=[n for n in range(ns[0],ns[-1]+1) if n not in set(ns)]
    print('   sıra boşlukları',len(eks),eks[:30])
    return seq,H,F
if __name__=='__main__':
    seq=0
    for v in ('01','02','03','04'):
        seq,H,F=cilt(v,seq)
    temiz.kaydet()
