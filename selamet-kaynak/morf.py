# -*- coding: utf-8 -*-
import re,os,json,logging,warnings
logging.disable(logging.CRITICAL); warnings.filterwarnings('ignore')
import zeyrek
_Z=zeyrek.MorphAnalyzer(); _n=0
ONB='morf_onbellek.json'
ONB_D=json.load(open(ONB,encoding='utf8')) if os.path.exists(ONB) else {}
TR=str.maketrans('âîûÂÎÛêô','aiuAİUeo')
def _z(w):
    global _Z,_n
    _n+=1
    if _n%4000==0:
        try: ok=bool(_Z._parse('kitaplardan'))
        except Exception: ok=False
        if not ok: _Z=zeyrek.MorphAnalyzer()
    try: return bool(_Z._parse(w))
    except Exception:
        _Z=zeyrek.MorphAnalyzer(); return False
def gecerli(w):
    """Türkçe çözümlenebilir kelime mi? (şapkalar ve kesmeler hoşgörülü)"""
    if w in ONB_D: return ONB_D[w]
    c=re.sub(r"[’‘`´]","'",w).translate(TR)
    if not c or not any(ch.isalpha() for ch in c): r=False
    else:
        ad=[c,c.replace("'",""),c.lower(),c.lower().replace("'","")]
        r=False
        for a in dict.fromkeys(ad):
            if len(a)>=2 and _z(a): r=True; break
    ONB_D[w]=r
    return r
def kaydet(): json.dump(ONB_D,open(ONB,'w',encoding='utf8'),ensure_ascii=False)
if __name__=='__main__':
    import time,pickle
    t=time.time()
    for w in ['peygam','ber','peygamber','Peygamber','olm','adığı','olmadığı','gem','iler','gemiler','sellem','vesellem','kitâbına','kitâbma','Onlan','Onları','İslâmm','İslâmın','zanm','zannı','ahn','alın','ta‘yîn','Mekke’de','birde','bir','de','imâmlarmın','imâmlarının','Sabahlamadan','hadîs','rivâyet','şartlan','şartları','denilmiş','denilm','iş']:
        print(w,gecerli(w),end=' | ')
    print(time.time()-t)
    K=pickle.load(open('model.pkl','rb'))[2]
    t=time.time(); n=0
    for k in list(K)[:3000]: n+=gecerli(k)
    print(n,'/3000',time.time()-t); kaydet()
