#!/usr/bin/env python3
# বই থেকে তোলা সারি sources/book/rows.json-এ যোগ করা: add_rows.py <ব্যাচ-ফাইল>
# ব্যাচ-ফাইলের লাইন:
#   P|চাবি|আরবি আয়াতাংশ|বাংলা অনুবাদ
#   সূরা|আয়াত|কুরআনের শব্দ (হরকত ছাড়া চলবে)|চাবি|অর্থ|মৌলিক শব্দ
#   U|সূরা|আয়াত   (এই আয়াত পর্যন্ত বইয়ের সব গোলাপি সারি তোলা শেষ)
import json,re,sys
def nn(s): return re.sub('[اأإآءئؤٱـ]','',re.sub(r'[^\u0621-\u064A\u0671]','',s)).replace('ى','ي')
B=json.load(open('sources/book/rows.json'));P={};su={};bad=[]
for l in open(sys.argv[1]).read().split('\n'):
    if not l.strip(): continue
    f=l.split('|')
    if f[0]=='P': P[f[1]]=f[2:4];continue
    if f[0]=='U': B['upto'][f[1]]=int(f[2]);continue
    s,a,w,p,mn,rt=f;s,a=int(s),int(a)
    if s not in su: su[s]={x[0]:x[2] for x in json.load(open('data/shabd/%03d.json'%s))}
    hit=[i for i,x in enumerate(su[s][a],1) if nn(x[0])==nn(w)]
    if not hit: bad.append((s,a,w,[x[0] for x in su[s][a]]));continue
    row=[s,a,hit[0],*P[p],mn,rt]
    if row not in B['rows']: B['rows'].append(row)
if bad: sys.exit('শব্দ মেলেনি, কিছু লেখা হয়নি: %r'%bad)
json.dump(B,open('sources/book/rows.json','w'),ensure_ascii=False,indent=0)
print('মোট সারি',len(B['rows']),B['upto'])
