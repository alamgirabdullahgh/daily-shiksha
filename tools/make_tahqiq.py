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
BAB={'2':'তাফ্‌ঈল (فَعَّلَ-يُفَعِّلُ)','3':'মুফা‘আলা (فَاعَلَ-يُفَاعِلُ)','4':'ইফ‘আল (أَفْعَلَ-يُفْعِلُ)','5':'তাফা‘‘উল (تَفَعَّلَ-يَتَفَعَّلُ)','6':'তাফা‘উল (تَفَاعَلَ-يَتَفَاعَلُ)','7':'ইনফি‘আল (اِنْفَعَلَ-يَنْفَعِلُ)','8':'ইফতি‘আল (اِفْتَعَلَ-يَفْتَعِلُ)','9':'ইফ‘ইলাল (اِفْعَلَّ-يَفْعَلُّ)','10':'ইস্তিফ‘আল (اِسْتَفْعَلَ-يَسْتَفْعِلُ)'}
F1={('\u064e','\u064f'):'نَصَرَ-يَنْصُرُ',('\u064e','\u0650'):'ضَرَبَ-يَضْرِبُ',('\u064e','\u064e'):'فَتَحَ-يَفْتَحُ',('\u0650','\u064e'):'سَمِعَ-يَسْمَعُ',('\u064f','\u064f'):'كَرُمَ-يَكْرُمُ',('\u0650','\u0650'):'حَسِبَ-يَحْسِبُ'}
def kind(r):
    r=re.sub('[^\u0621-\u064a]','',r)
    if len(r)!=3: return 'রুবা‘ঈ' if len(r)==4 else ''
    w='وي';h='ءأإؤئ'
    if any(c in h for c in r):return 'মাহমূয'
    if r[0] in w and r[2] in w:return 'লাফীফ'
    if r[0] in w:return 'মিছাল'
    if r[1] in w and r[2] in w:return 'লাফীফ'
    if r[1] in w:return 'আজওয়াফ'
    if r[2] in w:return 'নাকিস'
    if r[1]==r[2]:return 'মুদ‘আফ'
    return 'সালিম'
out={}
for lem,(root,vf) in ROOT.items():
    d={'k':kind(root),'f':int(vf)}
    if vf=='1':
        pc=clusters(lem);iv=CAND[lem].most_common(1)[0][0] if CAND[lem] else ''
        if len(pc)==3 and iv and (vow(pc[1]),iv) in F1:
            d['b']=F1[(vow(pc[1]),iv)]
            if d['k']=='সালিম':d['im']='يَ'+pc[0][0]+'\u0652'+pc[1][0]+iv+pc[2][0]+'\u064f'
    else: d['b']=BAB.get(vf,'')
    out[lem]=d
json.dump(out,open('data/verbs.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
n=len(out);print(n,'lemmas; with imperfect',sum('im' in v for v in out.values()),'; with bab',sum(bool(v.get('b')) for v in out.values()))
