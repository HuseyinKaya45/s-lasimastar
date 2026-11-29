import json,re,base64,sys,os
SUR=json.load(open('../son/sureler.json',encoding='utf8'))
sab=open('sablon.html',encoding='utf8').read()
cikis=sys.argv[1]
for v in '123456':
    D=json.load(open(f'../son/{v}.json',encoding='utf8'))
    ids=set()
    for u in D['u']:
        for b in u['b']:
            if b[0]=='g': ids.add(b[2])
            else: ids.update(re.findall(r'\x01([^\x02]+)\x02',b[2]))
    A={g['id']:g for s in json.load(open(f'../ara/{v}.json',encoding='utf8')) for g in s['imgs']}
    G={i:[base64.b64encode(open(f'../crop/{v}/{i}.png','rb').read()).decode(),A[i]['w']+6,A[i]['h']+6] for i in ids}
    h=sab.replace('/*CILT*/',v)
    h=h.replace('/*VERI*/',json.dumps([D],ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))
    h=h.replace('/*SURE*/',json.dumps(SUR,ensure_ascii=False,separators=(',',':')))
    h=h.replace('/*GORSEL*/',json.dumps(G,separators=(',',':')))
    f=os.path.join(cikis,f"Hak Dini Kur'an Dili - Cilt {v}.html")
    open(f,'w',encoding='utf8').write(h); print(v,len(h.encode('utf8')),len(ids))
