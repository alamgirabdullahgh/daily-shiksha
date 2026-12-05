#!/usr/bin/env python3
# প্রতিটি লাইনের জন্য cells বানায়: পূর্ণসংখ্যা = ওই পৃষ্ঠার শব্দ-তালিকার (আয়াত অনুযায়ী পরপর) সূচক,
# {"m":N} = আয়াত-শেষের নম্বর-চিহ্ন। লাইনের আরবি টোকেন ↔ শব্দ মেলানো হয় হরফ-কী দিয়ে।
import json,glob,re,os,difflib
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
LET=re.compile(r'[\u0621-\u064A\u0671-\u06D3]')
def key(s):
    s=''.join(c for c in s if LET.match(c) and c!='\u0640')
    for a in 'أإآٱ':s=s.replace(a,'ا')
    s=s.replace('ء','').replace('ى','ي').replace('ی','ي')
    return s
def num(t):
    d=''.join(str('٠١٢٣٤٥٦٧٨٩'.index(c)) for c in t if c in '٠١٢٣٤٥٦٧٨٩')
    return int(d) if d else None
bad=[]
for f in sorted(glob.glob(ROOT+'/data/pages/*.json')):
    d=json.load(open(f,encoding='utf8'))
    W=[w['ar'] for a in d['ayahs'] for w in a['words']]
    toks=[]  # (line_idx, token)
    for li,l in enumerate(d['lines']):
        if l['t']!='text':continue
        for t in l['text'].split():
            if LET.search(t):toks.append((li,'w',t))
            elif num(t) is not None:toks.append((li,'m',num(t)))
    wt=[x for x in toks if x[1]=='w']
    sm=difflib.SequenceMatcher(None,[key(x[2]) for x in wt],[key(w) for w in W],autojunk=False)
    mp={}  # token-index(in wt) -> word idx
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag in('equal','replace'):
            for k in range(min(i2-i1,j2-j1)):mp[i1+k]=j1+k
    cells=[[] for _ in d['lines']];wi=-1;used=set()
    for (li,kind,v) in toks:
        if kind=='m':cells[li].append({'m':v});continue
        wi+=1
        cells[li].append(mp.get(wi,{'x':v}))   # মেলেনি: শুধু আরবি দেখাবে
        if wi in mp:used.add(mp[wi])
    miss=[j for j in range(len(W)) if j not in used]
    if miss or any(isinstance(c,dict) and 'x' in c for cl in cells for c in cl):bad.append((d['page'],miss))
    for li,l in enumerate(d['lines']):
        if l['t']=='text':l['cells']=cells[li]
    json.dump(d,open(f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print('অমিল পৃষ্ঠা:',bad)
