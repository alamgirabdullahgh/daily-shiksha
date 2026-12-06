# প্রতিটি ক্রিয়ার লেমা থেকে: মুযারি' রূপ ও বাব/ওযন বের করে data/verbs.json (কর্পাস থেকে যাচাইযোগ্য, অনুমান নয়)
import json,glob,re,collections
MK=set('\u064b\u064c\u064d\u064e\u064f\u0650\u0651\u0652\u0670')
def clusters(s):
    out=[]
    for ch in s:
        if ch in MK and out: out[-1]+=ch
        elif ch not in'\u0640': out.append(ch)
    return out
def vow(c):
    for ch in c:
        if ch in'\u064e\u064f\u0650': return ch
    return ''
CAND=collections.defaultdict(collections.Counter);ROOT={}
for f in sorted(glob.glob('data/pages/*.json')):
    for a in json.load(open(f,encoding='utf-8'))['ayahs']:
        for w in a['words']:
            t=w.get('tags',[]);vf=[x for x in t if x.startswith('VF:')]
            if not vf or not {'PERF','IMPF','IMPV'}&set(t):continue
            ROOT[w['lem']]=(w['root'],vf[0][3:])
            if 'IMPF' in t and 'PASS' not in t and 'সর্বনাম' not in w.get('gr',''):
                cs=clusters(w['ar'].replace('\u0671','\u0627'))
                if len(cs)>=4 and cs[0][0] in 'يتنأ': CAND[w['lem']][vow(cs[2])]+=1
# ফর্ম-ভিত্তিক বাবের নাম (ওযনসহ)
BAB={'2':'تفعيل','3':'مفاعلة','4':'إفعال','5':'تفعّل','6':'تفاعل','7':'انفعال','8':'افتعال','9':'افعلال','10':'استفعال'}
F1={('\u064e','\u064f'):'نصر-ينصر',('\u064e','\u0650'):'ضرب-يضرب',('\u064e','\u064e'):'فتح-يفتح',('\u0650','\u064e'):'سمع-يسمع',('\u064f','\u064f'):'كرم-يكرم',('\u0650','\u0650'):'حسب-يحسب'}
def kind(r):
    r=re.sub('[^\u0621-\u064a]','',r)
    if len(r)!=3: return 'ر' if len(r)==4 else ''
    w='وي';h='ءأإؤئ'
    if any(c in h for c in r):return 'م'
    if r[0] in w and r[2] in w:return 'ل'
    if r[0] in w:return 'مث'
    if r[1] in w and r[2] in w:return 'ل'
    if r[1] in w:return 'أج'
    if r[2] in w:return 'ن'
    if r[1]==r[2]:return 'مض'
    return 'س'
# --- Arramooz (GPL) TriVerbTable: মূল ধাতু+মাযি → বাব-নম্বর (১ নাসারা ২ দারাবা ৩ ফাতাহা ৪ সামি'আ ৫ কারুমা ৬ হাসিবা) ---
TAB={};_p=None
for ln in open('sources/triverbtable.py',encoding='utf-8-sig').read().splitlines():
    m=re.match(r"^\tu'([^']+)':\{$",ln)
    if m:_p=m.group(1)
    m=re.search(r"'root':u'([^']+)','bab':(\d)",ln)
    if m and _p:TAB.setdefault(m.group(1),{}).setdefault(_p,[]).append(int(m.group(2)))
BL={1:'ن',2:'ض',3:'ف',4:'س',5:'ك',6:'ح'};BN={1:'نصر-ينصر',2:'ضرب-يضرب',3:'فتح-يفتح',4:'سمع-يسمع',5:'كرم-يكرم',6:'حسب-يحسب'}
def st(x):return re.sub('[\u064b-\u0652\u0670\u0671\u0640]','',x).replace('\u0671','\u0627')
def impf(P,root,b):
    r=st(root);P=st(P)
    if len(r)!=3:return ''
    w='وي'
    if r[1] in w and r[0] not in w and r[2] not in w and len(P)==3:return 'ي'+P[0]+{1:'و',2:'ي',4:'ا'}.get(b,'')+P[2] if b in(1,2,4) else ''
    if r[2] in w and r[0] not in w and r[1] not in w and len(P)==3 and P[2] in 'اىي':return 'ي'+P[0]+P[1]+{1:'و',2:'ي',4:'ى'}.get(b,'') if b in(1,2,4) else ''
    if r[0]=='و' and r[1] not in w and r[2] not in w and len(P)==3:return ('ي'+P[1]+P[2]) if b==2 else ('ي'+P) if b in(1,3,4,5,6) and b!=1 else ''
    if not any(c in w for c in r) and r[1]!=r[2] and len(P)==3:return 'ي'+P
    return ''
IMV={1:'\u064f',2:'\u0650',3:'\u064e',4:'\u064e',5:'\u064f',6:'\u0650'}
def lookup(lem,root):
    t=TAB.get(root)
    if not t:return None
    for k,v in t.items():
        if k==lem:return v[0]
    c=[v[0] for k,v in t.items() if st(k)==st(lem)]
    if c:return c[0]
    bs={v[0] for v in t.values()}
    if len(bs)==1:return bs.pop()          # এই ধাতুর একটাই বাব
    cs=clusters(lem)
    if len(cs)>=4 and cs[0][0] in 'يتنأ':     # লেমা মুযারি'-রূপ: মধ্য-হরকত দিয়ে বাছাই
        m=[b for b in sorted(bs) if IMV[b]==vow(cs[2])]
        if len(m)==1:return m[0]
    return None
out={}
for lem,(root,vf) in ROOT.items():
    d={'f':int(vf)}
    if vf=='1':
        pc=clusters(lem);iv=CAND[lem].most_common(1)[0][0] if CAND[lem] else ''
        if len(pc)==3 and iv and (vow(pc[1]),iv) in F1:
            d['b']=F1[(vow(pc[1]),iv)];d['k']=d['b'][0]   # বাবের সংক্ষিপ্ত অক্ষর: س ض ن ف ك ح
            if kind(root)=='س':d['im']='يَ'+pc[0][0]+'\u0652'+pc[1][0]+iv+pc[2][0]+'\u064f'
    else: d['b']=BAB.get(vf,'')
    if vf=='1':
        b=lookup(lem,root)
        if b:
            d['b']=BN[b];d['k']=BL[b];im=impf(lem,root,b)
            if im:d['im']=im
            else:d.pop('im',None)
    if vf!='1' and d.get('b'):
        d['k']=d['b']                       # ২য়–১০ম বাবে ব্র্যাকেটে বাবের নামই (إفعال, تفعيل …)
        r=st(root);P=st(lem)
        if len(r)==3 and not any(c in 'وي' for c in r) and r[1]!=r[2]:
            pat={'2':r,'3':r[0]+'ا'+r[1:],'4':'أ'+r,'5':'ت'+r,'6':'ت'+r[0]+'ا'+r[1:],'7':'ان'+r,'8':'ا'+r[0]+'ت'+r[1:],'10':'است'+r}.get(vf)
            if pat and P.replace('ا','ا')==pat:
                d['im']='ي'+(P if vf in('2','3','5','6') else P[1:] if vf in('4',) else P[1:])
    out[lem]=d
json.dump(out,open('data/verbs.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
n=len(out);print(n,'lemmas; with imperfect',sum('im' in v for v in out.values()),'; with bab',sum(bool(v.get('b')) for v in out.values()))
