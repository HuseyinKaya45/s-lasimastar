# -*- coding: utf-8 -*-
import re,pickle,collections,math
from morf import gecerli,kaydet
_c3,_c2,KEL=pickle.load(open('model.pkl','rb'))
TOP=sum(KEL.values())
def anahtar(w): return re.sub(r"[’‘`´]","'",w).lower()
KEN='“”«»()[]{},.;:!?"-–—…·'
def cek(t): return t.strip(KEN+"'’‘")
def K(t): return KEL[anahtar(cek(t))]
R_ARA=re.compile(r'[\x01-\x05]')
def harfli(t): return any(ch.isalpha() for ch in t)
def zayif(p):
    c=cek(p)
    if len(c)==1: return c not in ('o','O')
    return not gecerli(c)
def saglam(c):
    """birleşik biçim kabul edilebilir mi"""
    return gecerli(c) or KEL[anahtar(c)]>=3
def bol(s):
    """boşluksuz dizgiyi sözlüğe göre kelimelere ayır (DP)"""
    n=len(s); best=[(-1e18,0)]*(n+1); best[0]=(0,0)
    low=anahtar(s)
    for i in range(n):
        if best[i][0]<-1e17: continue
        for j in range(i+1,min(n,i+24)+1):
            w=low[i:j]; f=KEL[w.strip("'-")]
            if f>=2 and (len(w)>1 or w in ('o',)):
                sc=math.log(f/TOP)+1.2*len(w)
            elif len(w)>=3 and gecerli(s[i:j].strip("'-")): sc=math.log(0.5/TOP)+1.2*len(w)
            else: sc=-14-4*len(w) if j-i>1 else -22
            if best[i][0]+sc>best[j][0]: best[j]=(best[i][0]+sc,i)
    out=[];j=n
    while j>0:
        i=best[j][1]; out.append(s[i:j]); j=i
    return ' '.join(reversed(out))
def birlestir(x):
    x=re.sub(r'\(\s*s\s*\.\s*a\s*\.\s*v\s*\.?\s*\)','(s.a.v.)',x)
    x=re.sub(r'\(\s*r\s*\.\s*a\s*\.?\s*\)','(r.a.)',x)
    x=re.sub(r'\(\s*c\s*\.\s*c\s*\.?\s*\)','(c.c.)',x)
    T=x.split(' ')
    # 1) tek harf dizileri (harf harf aralıklı dizgi)
    out=[];i=0;n=len(T)
    def tekli(t): return len(t)<=2 and len(cek(t))<=1 and not R_ARA.search(t) and t!='' and (harfli(t) or t in ("’","‘","'","-"))
    while i<n:
        j=i
        while j<n and tekli(T[j]): j+=1
        if j-i>=4 and sum(1 for t in T[i:j] if harfli(t))>=4:
            out.append(bol(''.join(T[i:j]))); i=j
        else: out.append(T[i]); i+=1
    T=' '.join(out).split(' ')
    # 2) parça birleştirme
    out=[]; i=0; n=len(T)
    while i<n:
        t=T[i]
        if not t or R_ARA.search(t) or not harfli(t): out.append(t); i+=1; continue
        yap=None
        for k in range(min(6,n-i),1,-1):
            par=T[i:i+k]
            if any((not p) or R_ARA.search(p) for p in par): continue
            if any(re.search(r'[.,;:!?»”)\]]$',p) for p in par[:-1]): continue
            if any(re.match(r'^[«“(\[\d]',p) for p in par[1:]): continue
            if not all(harfli(p) or p in ("’","‘","'") for p in par): continue
            buyuk=all(cek(p).isupper() for p in par if harfli(p))
            if not buyuk and any(p[0].isupper() for p in par[1:] if p[0].isalpha()): continue
            c=cek(''.join(par))
            if not c: continue
            nz=sum(1 for p in par if zayif(p))
            if nz>=1 and saglam(c) and (nz>=k-1 or k==2):
                yap=k; break
        if yap: out.append(''.join(T[i:i+yap])); i+=yap
        else: out.append(t); i+=1
    x=' '.join(out)
    x=re.sub(r"(?<=[A-Za-zçğıöşüâîûÇĞİÖŞÜÂÎÛ])\s+([’‘'])\s*(?=[a-zçğıöşüâîû])",r"\1",x)
    x=re.sub(r"(?<=[a-zçğıöşüâîû])([’‘'])\s+(?=(?:d[ae]n|[dt][ae]|[ıiuü]n|n[ıiuü]n|[yn]?[ae]|[yn]?[ıiuü]|l[ae]r|d[ıiuü]r)\b)",r"\1",x)
    return x
DEG=[('m','ın'),('m','nı'),('n','rı'),('n','ri'),('h','lı'),('h','li'),('ü','lı')]
_dz={}
def duzelt_kel(c):
    if c in _dz: return _dz[c]
    r=c; k0=KEL[anahtar(c)]; g0=None
    if len(c)>=4 and c.isalpha() or ("'" in c or '’' in c):
        en=(0,None)
        for a,b in DEG:
            for m in re.finditer(a,c):
                if m.start()==0: continue
                d=c[:m.start()]+b+c[m.end():]
                kd=KEL[anahtar(d)]
                if kd>=3 and kd>en[0]:
                    if g0 is None: g0=gecerli(c)
                    if (not g0) or kd>=3*k0+3:
                        if gecerli(d): en=(kd,d)
        if en[1]: r=en[1]
    _dz[c]=r; return r
R_KELIME=re.compile(r"[A-Za-zÇĞİÖŞÜçğıöşüâîûÂÎÛ]+(?:['’‘][A-Za-zçğıöşüâîû]+)?")
def duzelt(x):
    x=re.sub(r'\b[tIl]bn([-üi])',r'İbn\1',x)
    x=re.sub(r'\bradtyallâhü','radıyallâhü',x)
    return R_KELIME.sub(lambda m:duzelt_kel(m.group(0)),x)
def temizle(x):
    par=re.split(r'([\x01\x03\x05][^\x02\x04]*[\x02\x04])',x)
    for i in range(0,len(par),2):
        if par[i].strip(): par[i]=duzelt(birlestir(par[i]))
    x=''.join(par)
    x=re.sub(r' {2,}',' ',x)
    x=re.sub(r'\s+([,;:!?])(?=\s|$)',r'\1',x)
    x=re.sub(r'(?<=[a-zçğıöşüâîû])\s+\.(?=\s|$)','.',x)
    return x.strip()
if __name__=='__main__':
    for s in ["382/284 «İbn-i Ö m er radtyallâhü a n h ü m â ’dan rivâyet edil",
      "«Sabahlam adan önce vitri kılın» buyurmuştur. İbn-i H ibbân ’ın rivâyetinde",
      "edildiğine göre Peygam ber sallallâhü aleyhi ve sellem : Peygam ber (s .a .v .)’in günah",
      "650/804 N o. lu H adîs: Birinden malını satmasını istemek ve fıatta indirimde beis olm adığı",
      "s a l l a l l â h ü a l e y h i v e s e l l e m o anda şunları söylemiştir: onlarla gem iler boyanır denilm iş.",
      "K İ T Â B Ü ’ S - S A L Â T ’ d a n T A T A V V U ' N A M A Z I B Â B I",
      "C EM Â A T N AM A ZI V E İM ÂM LIK B ÂBI   Y O L C U V E H A S T A N IN NAM AZI",
      "zanm verecek kadar dışarıda bir de o bu ve ki a) İnşân b) Yer H anelilerle S û re s i’nin şu âyeti İb n ü ’t-Tîn",
      "O nlan evlerinizden çıkarın; Hanefî imâmlarmdan Züfer'den İslâmm düşmanları kitâbma yazmıştır şartlan ve yasak ahn ve atın tbn-i Huzeyme Ibn-i Münzir in"]:
        print(temizle(s))
    kaydet()
