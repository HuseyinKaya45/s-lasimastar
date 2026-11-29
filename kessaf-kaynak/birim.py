# -*- coding: utf-8 -*-
"""doc/V.json -> son/V.json (birimler, Arapça eşleşmeleriyle) ; sureler.json  (Keşşâf)"""
import json,re,os,sys,collections
def duz(x): return re.sub(r'[\x01\x03\x05\x06\x08][^\x02\x04\x07\x09]*[\x02\x04\x07\x09]','',x).strip()
SN=0; SUR=[]
R_SURE=re.compile(r"^([A-ZÇĞİÖŞÜÂÎÛĀĪŪĞ‘’'ʿʾ\-]{2,}(?: [A-ZÇĞİÖŞÜÂÎÛĀĪŪ‘’'ʿʾ\-]+){0,2}(?: \(s\.a\.\))? SÛRESİ)(?:\s+(\S.*))?$",re.S)
R_AYET=re.compile(r'^(\d{1,3})(?:\s*[-–]\s*(\d{1,3}))?\s*[.\-–]\s*\S')
def cilt(v):
    global SN
    D=json.load(open(f'../doc/{v}.json',encoding='utf8')); B=D['B']; AR=D['AR']
    son=None; mx=max(q['s'] for q in B)
    for b in B:
        if b['t'] in 'ph' and duz(b.get('x','')).upper() in ('DİZİN','KARMA DİZİN','İNDEKS','DİZİN / INDEX') and b['s']>0.75*mx: son=b['s']; break
    ic=set()
    for b in B:
        if b['t'] in 'ph' and duz(b.get('x',''))=='İÇİNDEKİLER': ic.add(b['s']); ic.add(b['s']+1)
    B=[b for b in B if b['s'] not in ic and b['s']>=4 and (son is None or b['s']<son)]
    # sûre başlığı + devamı aynı blokta ise ayır
    B2=[]
    for b in B:
        if b['t'] in 'ph' and '\x01' not in b.get('x','')[:40]:
            m=R_SURE.match(duz(b['x']))
            if m and len(m.group(1))<45:
                B2.append(dict(t='S',x=m.group(1),s=b['s']))
                if m.group(2): B2.append(dict(t='h',x=m.group(2),s=b['s']))
                continue
        B2.append(b)
    B=B2
    # 1. geçiş: numaralı paragrafların Arapçası
    ai=0; A={}
    for i,b in enumerate(B):
        if b['t']!='p': continue
        mp=re.match(r'^\x08(\d{1,4})\x09\s*',b['x'])
        if not mp: continue
        n=int(mp.group(1)); j=None
        for k in range(ai,min(len(AR),ai+80)):
            if AR[k]['k']=='p' and AR[k]['no']==n: j=k; break
        b['pn']=n; b['x']=b['x'][mp.end():]
        if j is None: A[i]=([],[],False); continue
        once=[[a['id'],a['w'],a['h']] for a in AR[ai:j] if a['k'] in 'vc']
        vvar=any(a['k']=='v' for a in AR[ai:j])
        ids=[[AR[j]['id'],AR[j]['w'],AR[j]['h']]]; k=j+1
        while k<len(AR) and AR[k]['k']=='c' and AR[k-1].get('dip'):
            ids.append([AR[k]['id'],AR[k]['w'],AR[k]['h']]); k+=1
        ai=k; A[i]=(once,ids,vvar)
    # 2. geçiş: âyet satırları (bir sonraki numaralı paragraftan önce Arapçada âyet varsa)
    ayet=set(); bek=[]; sonay=0; sure_var=False
    for i,b in enumerate(B):
        if b['t']=='S': sonay=0; sure_var=True; bek=[]; continue
        if b['t']!='p': continue
        if i in A:
            if A[i][2]:
                for j,lo,hi in bek: ayet.add(j); b2=B[j]; b2['ay']=[lo,hi]
                if bek: sonay=max(hi for _,_,hi in bek)
            bek=[]; continue
        m=R_AYET.match(duz(b['x']))
        if m and sure_var:
            lo=int(m.group(1)); hi=int(m.group(2)) if m.group(2) else lo
            ref=max([sonay]+[h for _,_,h in bek])
            if ref<lo<=ref+12 and hi>=lo: bek.append((i,lo,hi))
    # 3. geçiş: birimler
    U=[];cur=None
    def yeni(k,**kw):
        nonlocal cur
        cur=dict(k=k,b=[],**kw); U.append(cur); return cur
    yeni('o',x='Başlangıç',s=4)
    for i,b in enumerate(B):
        t=b['t']; x=b.get('x','')
        if t=='S':
            SN+=1; ad=x[:-7].strip()
            SUR.append(dict(n=SN,ad=ad,c=int(v),s=b['s']))
            yeni('s',sn=SN,sa=ad,x=ad+' Sûresi',s=b['s']); cur['b'].append(['h',b['s'],x]); continue
        if t=='g': cur['b'].append(['g',b['s'],b['id']]); continue
        if t=='d': cur['b'].append(['d',b['s'],x,b.get('no')]); continue
        if t=='h':
            d=duz(x)
            if cur['k']=='o' and d==d.upper() and len(d)>=4 and any(ch.isalpha() for ch in d) and cur['b']: yeni('o',x=d,s=b['s'])
            cur['b'].append(['h',b['s'],x]); continue
        if i in ayet:
            lo,hi=b['ay']
            if cur['k']=='a' and not any(q[0]=='p' and len(q)>4 for q in cur['b']): cur['a']=[min(cur['a'][0],lo),max(cur['a'][1],hi)]
            else: yeni('a',sn=SN,sa=SUR[-1]['ad'],s=b['s'],a=[lo,hi])
            cur['b'].append(['p',b['s'],x,1]); continue
        if i in A:
            once,ids,_=A[i]
            if once: cur['b'].append(['a',b['s'],once])
            cur['b'].append(['p',b['s'],x,0,b['pn'],ids]); continue
        cur['b'].append(['p',b['s'],x])
    # âyet Arapçası, âyet meâlinden önce gelsin: ['a'] bloğunu birimin başındaki meâl satırlarının önüne al
    for u in U:
        if u['k']!='a': continue
        b=u['b']; k=next((j for j,q in enumerate(b) if q[0]=='a'),None)
        ilkn=next((j for j,q in enumerate(b) if q[0]=='p' and len(q)>4),None)
        if k is not None and ilkn is not None and k<ilkn:
            a=b.pop(k); b.insert(0,a)
    U=[u for u in U if u['b']]
    os.makedirs('../son',exist_ok=True)
    json.dump(dict(c=int(v),u=U),open(f'../son/{v}.json','w',encoding='utf8'),ensure_ascii=False)
    np_=len(A); na=sum(1 for q in A.values() if q[1])
    print(v,'birim',len(U),dict(collections.Counter(u['k'] for u in U)),'numaralı paragraf',np_,'Arapçası bulunan',na,'en uzun birim',max(len(u['b']) for u in U))
for v in sys.argv[1:] or '123456': cilt(v)
json.dump(SUR,open('../son/sureler.json','w',encoding='utf8'),ensure_ascii=False)
sys.stderr.write(str(len(SUR))+' sûre: '+' | '.join(s['ad'] for s in SUR)+'\n')
