import sys,pickle,json;sys.path.insert(0,'.')
import ayir
M=ayir.Uclu(); M.c3,M.c2,M.kel=pickle.load(open('model.pkl','rb'))
v=sys.argv[1]
import os; os.makedirs('ara',exist_ok=True)
out=ayir.cilt(v,M)
json.dump(out,open(f'ara/{v}.json','w'),ensure_ascii=False)
print(v,len(out),sum(len(s['imgs']) for s in out))
