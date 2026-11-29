# -*- coding: utf-8 -*-
"""ham/*.html -> hadis.json : {no: {x: metin, s: [cüz, sayfa], pid}}"""
import re,html,json,glob,os
D=str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789')
def temiz(t):
    t=re.sub(r'<a href="#p\d+".*?</a>','',t,flags=re.S)
    t=re.sub(r'<span[^>]*class="anchor"[^>]*></span>','',t)
    t=re.sub(r'<[^>]+>','',t)
    t=html.unescape(t)
    return re.sub(r'\s+',' ',t).strip()
H={};sira=[]
ids=sorted(int(os.path.basename(f)[:-5]) for f in glob.glob('ham/*.html'))
for p in ids:
    s=open(f'ham/{p}.html',encoding='utf8',errors='replace').read()
    m=re.search(r'<div class="nass"[^>]*>(.*?)</div>\s*<div',s,re.S)
    if not m: continue
    tm=re.search(r'<title>ج(\d+) - ص(\d+)',s)
    cs=[int(tm.group(1)),int(tm.group(2))] if tm else None
    bekle=None
    for par in re.findall(r'<p>(.*?)</p>',m.group(1),re.S):
        t=temiz(par)
        if bekle is not None:
            if len(t)>15 and not re.match(r'^[٠-٩]{1,4}\s*-',t):
                for n in bekle:
                    sira.append((n,p)); H.setdefault(n,dict(x=t,s=cs,p=p))
                bekle=None; continue
            bekle=None
        mm=re.match(r'^([٠-٩]{1,4})(?:\s*و\s*([٠-٩]{1,4}))?\s*-\s*(.*)$',t)
        if mm:
            nn=[int(mm.group(1).translate(D))]+([int(mm.group(2).translate(D))] if mm.group(2) else [])
            if len(mm.group(3))>15:
                for n in nn:
                    sira.append((n,p))
                    if n not in H: H[n]=dict(x=mm.group(3),s=cs,p=p)
            else: bekle=nn
json.dump(H,open('hadis.json','w',encoding='utf8'),ensure_ascii=False)
ns=sorted(H)
print('sayfa',len(ids),'hadis',len(H),ns[:5],ns[-5:] if ns else None)
if ns: print('eksik',[n for n in range(1,ns[-1]+1) if n not in H][:60])
geri=[(a,b) for a,b in zip(sira,sira[1:]) if b[0]<a[0]]
print('sıra geri gidiş',len(geri),geri[:10])
