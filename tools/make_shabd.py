#!/usr/bin/env python3
# data/pages → data/shabd/ (সূরাভিত্তিক শব্দ-সারণি ও লেমা-সূচি)
import json,glob,re,os,collections
ay=collections.defaultdict(lambda:{'t':'','w':{}})
for f in sorted(glob.glob('data/pages/*.json')):
    for a in json.load(open(f))['ayahs']:
        x=ay[a['s'],a['a']]
        x['t']=x['t'] or re.sub(r'^[০-৯\d]+\s*[.।]\s*','',' '.join(re.sub(r'\[[০-৯\d]+\]','',a.get('trBn') or '').split()))
        for w in a['words']: x['w'][w['i']]=[w['ar'],w.get('bn') or '',w.get('lem') or '',w.get('root') or '',w.get('gr') or '']
os.makedirs('data/shabd',exist_ok=True)
F=json.load(open('sources/book_forms.json'))
def bare(s): return re.sub('[ٱأإآ]','ا',re.sub(r'[\u064B-\u065F\u0670\u0640]','',s)).replace('ى','ي')
def extra(lm,gr):
    k=bare(lm); plain=lambda s:re.sub(r'[\u064B-\u0652]','',s)
    if gr.startswith('ক্রিয়া') or gr.startswith('ফে'): return '- '+plain(F['verb'][k]) if k in F['verb'] else ''
    return '(ج) '+plain(F['noun'][k]) if k in F['noun'] else ''
dump=lambda p,o:json.dump(o,open(p,'w'),ensure_ascii=False,separators=(',',':'))
lem={}
su=collections.defaultdict(list)
for (s,a),x in sorted(ay.items()):
    ws=[x['w'][i] for i in sorted(x['w'])]
    su[s].append([a,x['t'],ws])
    for n,(ar,bn,l,r,gr) in enumerate(ws):
        x_=extra(l,gr) if l else ''
        ws[n]=[ar,bn,l,r]+([x_] if x_ else [])
        e=lem.setdefault((l or ar,r),[{},{},[]])
        e[0][bn]=e[0].get(bn,0)+1; e[1][ar]=1; e[2].append(s*1000000+a*1000+n)
# বই থেকে হাতে তোলা ঘর: একই লেমা+ধাতু যেখানে আছে সব জায়গায় বসে
B=json.load(open('sources/book/fatiha.json'))
src={x[0]:x[2] for x in su[1]}
K={}
for k,v in B['words'].items():
    a,i=map(int,k.split(':')); w=src[a][i-1]; K[w[2],w[3]]=v
for v in su.values():
    for x in v:
        for n,w in enumerate(x[2]):
            if (w[2],w[3]) in K: m,f=K[w[2],w[3]]; x[2][n]=[w[0],m,f,w[3],'',1]
for x in su[1]:
    x.append(B['trans'][str(x[0])]); assert sum(c for c,_ in x[3])==len(x[2]),x[0]
for s,v in su.items(): dump('data/shabd/%03d.json'%s,v)
dump('data/shabd/lemmas.json',[[l,r,sorted(m,key=m.get,reverse=True),list(f),p] for (l,r),(m,f,p) in lem.items()])
print(len(su),len(ay),sum(len(e[2]) for e in lem.values()),len(lem))
