# -*- coding: utf-8 -*-
"""doc/V.json -> son/V.json (birimler) ; sureler.json"""
import json,re,os,sys
def duz(x): return re.sub(r'[\x01\x03\x05\x06\x08][^\x02\x04\x07\x09]*[\x02\x04\x07\x09]','',x).strip()
SN=0; SUR=[]
def cilt(v):
    global SN
    B=json.load(open(f'../doc/{v}.json',encoding='utf8'))
    # içindekiler sayfalarını at
    ic=set()
    for b in B:
        if b['t'] in 'ph' and duz(b.get('x','')).upper().replace('İ','I') in ('IÇINDEKILER','İÇİNDEKİLER'.replace('İ','I')): ic.add(b['s']); ic.add(b['s']+1)
    B=[b for b in B if b['s'] not in ic and b['s']>=4]
    U=[];cur=None
    def yeni(k,**kw):
        nonlocal cur
        cur=dict(k=k,b=[],**kw); U.append(cur); return cur
    yeni('o',x='Başlangıç',s=4)
    mealde=False
    B2=[]
    for b in B:
        if b['t']=='p':
            m=re.match(r"^([A-ZÇĞİÖŞÜÂÎÛĀĪŪ‘’'\- ]{2,40} SÛRESİ) (\S.*)$",b['x'],re.S)
            if m and '\x01' not in m.group(1):
                B2.append(dict(t='h',x=m.group(1),s=b['s'])); B2.append(dict(b,x=m.group(2))); continue
        B2.append(b)
    B=B2
    for b in B:
        t=b['t']; x=b.get('x',''); d=duz(x) if t!='g' else ''
        if t=='h' and re.fullmatch(r"[A-ZÇĞİÖŞÜÂÎÛĀĪŪ‘’'ʿʾ\- ]{2,40} SÛRESİ",d) :
            SN+=1; ad=d[:-7].strip()
            SUR.append(dict(n=SN,ad=ad,c=int(v),s=b['s']))
            eski=cur; yeni('s',sn=SN,sa=ad,x=ad+' Sûresi',s=b['s'])
            # sûre başlığından önceki Arapça başlık görseli yeni birime
            while eski['b'] and eski['b'][-1][0]=='g': cur['b'].insert(0,eski['b'].pop())
            cur['b'].append(['h',b['s'],x]); mealde=False; continue
        if t=='h' and d.replace(' ','') in ('Meâl-iŞerîfi','MEÂL-İŞERÎFİ','Meâl-işerîfi'):
            eski=cur; tasi=[]
            while eski['b'] and eski['b'][-1][0] in 'gd':
                tasi.insert(0,eski['b'].pop())
            # sondaki dipnotlar eski birimde kalsın, görseller yeniye
            gs=[q for q in tasi if q[0]=='g']; ds=[q for q in tasi if q[0]=='d']
            eski['b'].extend(ds)
            yeni('a',sn=cur.get('sn') if False else eski.get('sn'),sa=eski.get('sa'),s=(gs[0][1] if gs else b['s']),a=[])
            cur['b'].extend(gs); cur['b'].append(['h',b['s'],x]); mealde=True; continue
        if t=='h' and cur['k']=='o' and d==d.upper() and len(d)>=4 and any(ch.isalpha() for ch in d) and len(cur['b'])>0:
            yeni('o',x=d.title() if False else d,s=b['s'])
        if t=='g': cur['b'].append(['g',b['s'],b['id']])
        elif t=='d': cur['b'].append(['d',b['s'],x,b.get('no')])
        elif t=='h': cur['b'].append(['h',b['s'],x]); 
        else:
            nums=[int(n) for n in re.findall(r'\((\d{1,3})\)',d)]
            if mealde and (b.get('m') or nums):
                cur['b'].append(['p',b['s'],x,1]); cur['a'].extend(nums)
            else:
                if mealde and cur['k']=='a': mealde=False
                cur['b'].append(['p',b['s'],x])
        if t=='h' and mealde and d: pass
    U=[u for u in U if u['b']]
    # Meâl başlığı ile meâl metni arasına düşen dipnotları meâlin sonuna al
    for u in U:
        b=u['b']; i=0
        while i<len(b):
            if b[i][0]=='h' and i+1<len(b) and b[i+1][0]=='d':
                j=i+1
                while j<len(b) and b[j][0]=='d': j+=1
                k=j
                while k<len(b) and b[k][0]=='p' and len(b[k])>3 and b[k][3]: k+=1
                if k>j:
                    ds=b[i+1:j]; u['b']=b=b[:i+1]+b[j:k]+ds+b[k:]
            i+=1
    for u in U:
        if u['k']=='a':
            a=[n for n in u['a'] if n>0]
            # ardışık artan dizinin uçları
            u['a']=[min(a),max(a)] if a else []
            u['x']=(u['sa'] or '')+' '+(f"{u['a'][0]}–{u['a'][1]}" if a and u['a'][0]!=u['a'][1] else (str(u['a'][0]) if a else ''))
    os.makedirs('../son',exist_ok=True)
    json.dump(dict(c=int(v),u=U),open(f'../son/{v}.json','w',encoding='utf8'),ensure_ascii=False)
    import collections
    print(v,'birim',len(U),dict(collections.Counter(u['k'] for u in U)),'âyetsiz bölüm',sum(1 for u in U if u['k']=='a' and not u['a']))
for v in '123456': cilt(v)
json.dump(SUR,open('../son/sureler.json','w',encoding='utf8'),ensure_ascii=False)
print(len(SUR),[(s['n'],s['ad']) for s in SUR])
