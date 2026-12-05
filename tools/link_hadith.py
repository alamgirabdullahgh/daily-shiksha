#!/usr/bin/env python3
"""আয়াত ↔ হাদিস মেলানো: হাদিসের আরবি মতনে আয়াতের হুবহু উদ্ধৃতি খুঁজে (যাচাইযোগ্য মিল)।
ব্যবহার: SRC=<hadith editions ফোল্ডার> python3 tools/link_hadith.py
আউটপুট: data/hadith/<সূরা>.json (সূরা অনুযায়ী আয়াত→হাদিস-তালিকা), data/hadith/meta.json
"""
import json,os,re,glob,collections
SRC=os.environ.get('SRC','/home/claude/src/h')
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOKS={'bukhari':'সহীহ বুখারী','muslim':'সহীহ মুসলিম','abudawud':'সুনান আবু দাউদ','tirmidhi':"জামে' তিরমিযী",'nasai':'সুনান নাসাঈ','ibnmajah':'সুনান ইবনু মাজাহ'}
DIAC=re.compile('[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED\u0640]')
def norm(s):
    s=DIAC.sub('',s)
    s=re.sub('[إأآٱ]','ا',s).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي')
    s=re.sub('[^\u0621-\u064A ]',' ',s)
    return s.split()
# কুরআনের আয়াত-টেক্সট
ay={}
for f in sorted(glob.glob(ROOT+'/data/pages/*.json')):
    for a in json.load(open(f))['ayahs']:
        if a['part'] in('full','start'):
            ay[(a['s'],a['a'])]=norm(' '.join(w['ar'] for w in a['words']))
        elif (a['s'],a['a']) not in ay: ay[(a['s'],a['a'])]=norm(' '.join(w['ar'] for w in a['words']))
W=6
sh=collections.defaultdict(set)
for k,ws in ay.items():
    for i in range(len(ws)-W+1): sh[tuple(ws[i:i+W])].add(k)
# সম্পূর্ণ ছোট আয়াত (৪–৫ শব্দ) শুধু অনন্য হলে
full=collections.defaultdict(list)
for k,ws in ay.items():
    if 4<=len(ws)<W: full[tuple(ws)].append(k)
full={k:v[0] for k,v in full.items() if len(v)==1 and len(k)>=4}
def load(e):
    return {h['hadithnumber']:h for h in json.load(open(f'{SRC}/{e}.json'))['hadiths']}
out=collections.defaultdict(lambda:collections.defaultdict(list));n=0
for b,bn in BOOKS.items():
    ar,en,bnl=load('ara-'+b),load('eng-'+b),load('ben-'+b)
    for num,h in ar.items():
        t=norm(h['text']);hits=collections.Counter()
        for i in range(len(t)-W+1):
            for k in sh.get(tuple(t[i:i+W]),()): hits[k]+=1
        for L in (4,5):
            for i in range(len(t)-L+1):
                k=full.get(tuple(t[i:i+L]))
                if k and len(ay[k])==L: hits[k]+=1
        if not hits: continue
        # বেশি মিলের আয়াত রাখো; একই হাদিসে ≤৮টি আয়াত
        for k,c in hits.most_common(8):
            if c<1: continue
            g=[x['grade'] for x in (en.get(num,{}).get('grades') or [])][:3]
            out[k[0]][k[1]].append({'b':b,'n':num,'ar':h['text'][:1500],'en':en.get(num,{}).get('text','')[:1500],
              'bn':bnl.get(num,{}).get('text','')[:1500],'g':g,'how':'quote','m':c});n+=1

# হাতে বাছাই (উসূলুল ফিকহের দলিল): উদ্ধৃতি নেই, কিন্তু আয়াতের উসূলী প্রয়োগে বহুল-উল্লেখিত। মালিকের উদাহরণ ৪:৫৯।
CURATED=[(4,59,'abudawud',3592,'উসূলুল ফিকহে কিতাব→সুন্নাহ→ইজতিহাদের ক্রম প্রসঙ্গে বহুল-উদ্ধৃত মু\'আয ইবনু জাবাল (রাঃ)-এর হাদিস। সনদ নিয়ে মুহাদ্দিসদের আপত্তি আছে (আলবানী, যুবায়ের আলী যাঈ: দ\'ঈফ); দলিল হিসেবে সাবধানে পড়ুন।'),
         (4,59,'tirmidhi',1327,'একই মু\'আয (রাঃ)-এর হাদিস; আলবানী ও আহমাদ শাকির: দ\'ঈফ। শব্দ "ইজমা" সরাসরি নেই; ইজমা ও কিয়াস উসূলবিদদের অন্য দলিল থেকে।')]
for s_,a_,b_,n_,note in CURATED:
    ar,en,bnl=load('ara-'+b_),load('eng-'+b_),load('ben-'+b_)
    out[s_][a_].insert(0,{'b':b_,'n':n_,'ar':ar[n_]['text'][:1500],'en':en[n_]['text'][:1500],'bn':bnl[n_]['text'][:1500],
      'g':[x['grade'] for x in en[n_]['grades']][:3],'how':'curated','note':note,'m':0})
os.makedirs(ROOT+'/data/hadith',exist_ok=True)
for s,d in out.items():
    json.dump({str(a):v for a,v in d.items()},open(f'{ROOT}/data/hadith/{s:03d}.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump({'books':BOOKS,'links':n,'method':'হাদিসের আরবি মতনে আয়াতের ৬+ শব্দের হুবহু উদ্ধৃতি (হরকত বাদ দিয়ে মিলিয়ে)','source':'fawazahmed0/hadith-api (Unlicense)'},open(ROOT+'/data/hadith/meta.json','w'),ensure_ascii=False)
print('links',n,'surahs',len(out))
