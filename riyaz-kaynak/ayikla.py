# -*- coding: utf-8 -*-
"""ham/*.html (Şâmile 2348) -> hadis.json : {no: {x, p}}"""
import re,html,json,glob,os
D=str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789')
def temiz(t):
    t=re.sub(r'<a href="#p\d+".*?</a>','',t,flags=re.S)
    t=re.sub(r'<span class="c2">\s*\([٠-٩]+\)\s*</span>','',t)       # dipnot işaretleri
    t=re.sub(r'<[^>]+>','',t); t=html.unescape(t)
    t=re.sub(r'⦗[٠-٩]+⦘','',t)
    t=re.sub(r'\s+([.،؛:])',r'\1',re.sub(r'\s+',' ',t)).strip()
    return t
H={};sira=[];cur=None
ids=sorted(int(os.path.basename(f)[:-5]) for f in glob.glob('../ham/*.html'))
for p in ids:
    s=open(f'../ham/{p}.html',encoding='utf8',errors='replace').read()
    m=re.search(r'<div class="nass"[^>]*>(.*?)</div>\s*<div',s,re.S)
    if not m: continue
    govde=m.group(1).split('<hr>')[0]
    for par in re.findall(r'<p(?: class="[^"]*")?>(.*?)</p>',govde,re.S):
        t=temiz(par)
        if not t: continue
        mm=re.match(r'^([٠-٩]{1,4})\s*-\s*(.+)$',t,re.S)
        if mm and not re.match(r'^(باب|كتاب)',mm.group(2)):
            n=int(mm.group(1).translate(D))
            if n not in H: H[n]=dict(x=mm.group(2),p=p); cur=n; sira.append(n)
            else: cur=None
            continue
        if mm or re.match(r'^(باب|كتاب)\s',t) or re.match(r'^قَ?الَ? اللهُ? تَعَالَى',t): cur=None; continue
        if cur is not None: H[cur]['x']+='\n'+t
json.dump(H,open('../hadis.json','w',encoding='utf8'),ensure_ascii=False)
ns=sorted(H)
print('sayfa',len(ids),'hadis',len(H),ns[:3],ns[-3:] if ns else None,'eksik',[n for n in range(1,(ns[-1] if ns else 0)+1) if n not in H][:30])
print('sıra dışı',sum(1 for a,b in zip(sira,sira[1:]) if b!=a+1))
