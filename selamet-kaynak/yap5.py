# -*- coding: utf-8 -*-
"""Şâmile'den alınan harekeli hadis metinlerini içerik eşleştirmesine göre yerleştirir -> veri3.json, gorsel3.json"""
import json,re,glob,collections
V=json.load(open('veri2.json',encoding='utf8')); G=json.load(open('gorsel2.json'))
H=json.load(open('../sh/hadis.json',encoding='utf8'))
ES=[]
for f in sorted(glob.glob('../sh/es2/*.txt')):
    for l in open(f,encoding='utf8'):
        a=l.strip().split('|')
        if len(a)==2: ES.append((int(a[0]),None if a[1]=='-' else int(a[1])))
ES.sort()
var={u['n'] for d in V for u in d['u'] if u['k']=='h'}
AT=collections.defaultdict(list); son=None; ek=0; bosta=[]
for sam,sel in ES:
    x=H[str(sam)]['x']
    if sel is not None and sel in var:
        AT[sel].append([sam,x,0]); son=sel
    elif son is not None:
        AT[son].append([sam,x,1]); ek+=1          # ek rivayet / ayrı bölümü olmayan hadis: önceki hadisin altına
    else: bosta.append(sam)
# sıra takası olan yerlerde ekler yanlış yere gitmesin diye: her birimde ana metin başa
for k in AT: AT[k].sort(key=lambda t:(t[2],t[0]))
say=0
for d in V:
    for i,u in enumerate(d['u']):
        if u['k']!='h' or u['n'] not in AT or not any(t[2]==0 for t in AT[u['n']]): continue
        u['at']=AT[u['n']]; say+=1
        for no in u.pop('ar',[]): pass
        while u['b'] and u['b'][0][0]=='g': u['b']=u['b'][1:]
        if i>0:
            o=d['u'][i-1]
            while len(o['b'])>1 and o['b'][-1][0]=='g': o['b']=o['b'][:-1]
kullan=set()
for d in V:
    for u in d['u']:
        kullan.update('K%d'%n for n in u.get('ar',[]))
        for b in u['b']:
            if b[0]=='g': kullan.add(b[2])
            else: kullan.update(re.findall(r'\x01([^\x02]+)\x02',b[2]))
for k in list(G):
    if k not in kullan: G.pop(k)
json.dump(V,open('veri3.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
json.dump(G,open('gorsel3.json','w'),separators=(',',':'))
top=[u for d in V for u in d['u'] if u['k']=='h']
print('hadis birimi',len(top),'| Şâmile metni gelen',say,'| ek olarak eklenen rivayet',ek,'| boşta',bosta)
print('metinsiz birimler',[u['n'] for u in top if 'at' not in u])
print('  bunlardan kitap görseli olan',[u['n'] for u in top if 'at' not in u and 'ar' in u])
