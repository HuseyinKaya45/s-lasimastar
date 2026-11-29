import re,html
W=re.compile(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>')
def sayfalar(v):
    """yield (no, w, h, [satir]) ; satir = dict(x0,y0,x1,y1,words=[(x0,y0,x1,y1,t)])"""
    s=open(f'bb/{v}.html',encoding='utf8').read()
    for i,pg in enumerate(re.split(r'<page ',s)[1:],1):
        m=re.match(r'width="([\d.]+)" height="([\d.]+)"',pg)
        L=[]
        for ln in re.findall(r'<line [^>]*>(.*?)</line>',pg,re.S):
            ws=[(float(a),float(b),float(c),float(d),html.unescape(t)) for a,b,c,d,t in W.findall(ln)]
            if ws: L.append({'x0':min(w[0] for w in ws),'y0':min(w[1] for w in ws),'x1':max(w[2] for w in ws),'y1':max(w[3] for w in ws),'w':ws})
        L.sort(key=lambda l:(round(l['y0']/4),l['x0']))
        yield i,float(m.group(1)),float(m.group(2)),L
