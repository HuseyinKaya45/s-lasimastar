# -*- coding: utf-8 -*-
"""Arapça kitaptan kesilen hadisleri veri.json / gorsel.json içine yerleştirir -> veri2.json, gorsel2.json"""
import json,base64,re,collections
V=json.load(open('veri.json',encoding='utf8')); G=json.load(open('gorsel.json'))
M=json.load(open('../ar/had.json'))
harita=collections.defaultdict(list)
for no,(w,h,sel) in sorted(M.items(),key=lambda t:int(t[0])):
    if sel!='-': harita[int(sel)].append(int(no))
say=0; kalk=set()
for d in V:
    for u in d['u']:
        if u['k']!='h' or u['n'] not in harita: continue
        u['ar']=harita[u['n']]; say+=1
        while u['b'] and u['b'][0][0]=='g': kalk.add(u['b'][0][2]); u['b']=u['b'][1:]
        i=d['u'].index(u)
        if i>0:
            o=d['u'][i-1]
            while len(o['b'])>1 and o['b'][-1][0]=='g': kalk.add(o['b'][-1][2]); o['b']=o['b'][:-1]
        for no in u['ar']:
            w,h,_=M[str(no)]
            G['K%d'%no]=[base64.b64encode(open(f'../ar/had/K{no}.png','rb').read()).decode(),w,h]
kullan=set()
for d in V:
    for u in d['u']:
        for b in u['b']:
            if b[0]=='g': kullan.add(b[2])
            else: kullan.update(re.findall(r'\x01([^\x02]+)\x02',b[2]))
for i in kalk-kullan: G.pop(i,None)
json.dump(V,open('veri2.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
json.dump(G,open('gorsel2.json','w'),separators=(',',':'))
top=sum(1 for d in V for u in d['u'] if u['k']=='h')
print('hadis birimi',top,'kitaptan Arapçası gelen',say,'eşleşmeyen birimler',[u['n'] for d in V for u in d['u'] if u['k']=='h' and 'ar' not in u][:60])
print('eşleşmeyen kitap hadisleri',[int(n) for n,v in M.items() if v[2]=='-'])
