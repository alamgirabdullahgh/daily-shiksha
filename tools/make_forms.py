#!/usr/bin/env python3
# বইয়ের OCR লেখা থেকে বহুবচন "(ج)" ও মাযি-মুযারি' জোড়া → sources/book_forms.json
# চালানো: python3 tools/make_forms.py বই.txt
import re,sys,json
t=open(sys.argv[1],errors='ignore').read()
W=r'[\u0621-\u065F\u0670\u0671]{2,}'
def bare(s): return re.sub('[ٱأإآ]','ا',re.sub(r'[\u064B-\u065F\u0670\u0640]','',s)).replace('ى','ي')
n,v={},{}
for a,b in re.findall(rf'({W}) *[(（] *ج *[)）] *({W})',t): n.setdefault(bare(a),b)
for a,b in re.findall(rf'^({W}) *[-–] *({W}) *$',t,re.M):
    if bare(b)[0] in 'يتا' and bare(a)!=bare(b): v.setdefault(bare(a),b)
json.dump({'noun':n,'verb':v},open('sources/book_forms.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(n),len(v))
