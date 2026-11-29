import sys
h=open('sablon.html',encoding='utf8').read()
v=open('veri3.json',encoding='utf8').read().replace('</','<\\/')
g=open('gorsel3.json').read().replace('</','<\\/')
h=h.replace('/*VERI*/',v).replace('/*GORSEL*/',g)
open(sys.argv[1],'w',encoding='utf8').write(h); print(len(h.encode('utf8')))
