# -*- coding: utf-8 -*-
"""son/VV.json -> veri.json (birimler) + görseller"""
import json,re,base64,os,sys
def gen(v):
    return {g['id']:g for s in json.load(open(f'ara/{v}.json',encoding='utf8')) for g in s['imgs']}
def cilt(v,once):
    D=json.load(open(f'son/{v}.json',encoding='utf8')); B=D['B']; F=D['F']; G=gen(v)
    B=[b for b in B if b['s']>=5]
    for b in B:
        if b['t']=='h':
            hf=[ch for ch in b['x'] if ch.isalpha()]
            if not hf or sum(1 for ch in hf if ch.isupper())/len(hf)<0.6 or len(hf)<4: b['t']='p'; b['orta']=1
    fh={f['a']:f for f in F if 'a' in f}
    # 2. geçiş: eksik hadisleri fihrist sayfasına göre yerleştir
    idx={b['had'][0]:i for i,b in enumerate(B) if b['t']=='p' and b.get('had')}
    var=sorted(idx)
    if var:
        lo,hi=once+1,max(var)
        eksik=[n for n in range(lo,hi+1) if n not in idx]
        ek=0
        for n in eksik:
            onc=max([k for k in idx if k<n],default=None); son=min([k for k in idx if k>n],default=None)
            i0=idx[onc]+1 if onc else 0; i1=idx[son] if son else len(B)
            # sonraki hadisin Arapça bloğu aralığın dışında kalsın
            pf=fh.get(n,{}).get('s')
            ad=[]
            for i in range(i0,i1):
                b=B[i]
                if b['t']!='p' or b.get('had') or i==0: continue
                j=i-1
                while j>=0 and B[j]['t']=='d': j-=1
                if j<i0-1 or B[j]['t']!='g' or B[j].get('had'): continue
                g=G.get(B[j]['id'])
                if not g or g['w']<380 or g['h']<40: continue
                if not re.match(r'^[\d«“"(]',b['x']): continue
                ad.append((i,j))
            if not ad: continue
            if pf: ad.sort(key=lambda t:(abs(B[t[0]]['s']-pf)>1, t[0]))
            i,j=ad[0]
            B[i]['had']=[n,None]; B[j]['had']=n; idx[n]=i; ek+=1
            B[i]['x']=re.sub(r'^[\d\s/]{3,14}(?=[«“"—\-–A-ZÇĞİÖŞÜ(])','',B[i]['x']).lstrip()
        print(v,'fihristle eklenen',ek,'kalan eksik',len([n for n in range(lo,hi+1) if n not in idx]))
    # birimler
    U=[];cur=None
    def yeni(k,**kw):
        nonlocal cur
        cur=dict(k=k,b=[],**kw); U.append(cur)
    yeni('b',x='Giriş',s=5)
    for i,b in enumerate(B):
        t=b['t']
        if t=='g' and b.get('had'):
            yeni('h',n=b['had'],s=b['s'])
        elif t=='p' and b.get('had') and not (cur['k']=='h' and cur.get('n')==b['had'][0] and not cur.get('ok')):
            yeni('h',n=b['had'][0],s=b['s'])
        elif t=='h' and (cur['k']=='h' or len(cur['b'])>0 and not all(x[0]=='h' for x in cur['b'])):
            if len(b['x'])>=4 and not re.search(r'[\x01]',b['x']): yeni('b',x=b['x'],s=b['s'])
        if t=='p' and b.get('had'):
            cur['ok']=1; cur['alt']=b['had'][1]
        x=b.get('x','')
        x=re.sub(r'\x05(\d+)\x04(\S*)',lambda m:m.group(2)+' \x03'+m.group(1)+'\x04',x)
        if t=='g': cur['b'].append(['g',b['s'],b['id']])
        elif t=='d': cur['b'].append(['d',b['s'],x,b.get('no')])
        elif t=='h': cur['b'].append(['h',b['s'],x])
        else: cur['b'].append(['p',b['s'],x]+([1] if b.get('had') else []))
    U=[u for u in U if u['b']]
    for u in U:
        u.pop('ok',None)
        if u['k']=='h':
            f=fh.get(u['n'])
            u['x']=f['x'] if f and f['x'] else ''
            if u.get('alt') is None and f: u['alt']=f['b']
        if u['k']=='b' and u['x']=='Cilt başı':
            ilk=next((b[2] for b in u['b'] if b[0]=='h'),None)
    konu=[[f['x'],f['s']] for f in F if 'a' not in f and f.get('s') and len(f['x'])>3]
    son=max([u['n'] for u in U if u['k']=='h'],default=once)
    return dict(c=int(v),u=U,f=konu,ss=D['fih']-1),son,G
if __name__=='__main__':
    V=[];once=0;IM={}
    for v in ('01','02','03','04'):
        d,once,G=cilt(v,once); V.append(d)
        ids=set()
        for u in d['u']:
            for b in u['b']:
                if b[0]=='g': ids.add(b[2])
                else: ids.update(re.findall(r'\x01([^\x02]+)\x02',b[2]))
        for i in ids:
            IM[i]=[base64.b64encode(open(f'crop/{v}/{i}.png','rb').read()).decode(),G[i]['w']+6,G[i]['h']+6]
        print(v,'birim',len(d['u']),'hadis',sum(1 for u in d['u'] if u['k']=='h'),'bölüm',sum(1 for u in d['u'] if u['k']=='b'),'konu',len(d['f']),'görsel',len(ids))
    json.dump(V,open('veri.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
    json.dump(IM,open('gorsel.json','w'),separators=(',',':'))
    print(os.path.getsize('veri.json'),os.path.getsize('gorsel.json'))
    for d in V:
        print(d['c'],[ (u['k'],u.get('n'),u.get('x','')[:28],u['s'],len(u['b'])) for u in d['u'][:9]])
