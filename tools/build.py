#!/usr/bin/env python3
# Daily Shiksha data builder. Sources (cloned into SRC): see README.md
import json,sqlite3,collections,os,re,sys
SRC=os.environ.get('SRC','/home/claude/src');OUT=os.path.join(os.path.dirname(__file__),'..','data')
# ---- morphology -> words
mor=collections.defaultdict(list)
for l in open(f'{SRC}/quran-morphology/quran-morphology.txt',encoding='utf8'):
    p=l.rstrip('\n').split('\t')
    if len(p)<4:continue
    s,a,w,g=map(int,p[0].split(':'));mor[(s,a,w)].append({'form':p[1],'pos':p[2],'tags':p[3].split('|')})
def root_lem(segs):
    r=l=None
    for sg in segs:
        for t in sg['tags']:
            if t.startswith('ROOT:'):r=t[5:]
            if t.startswith('LEM:'):l=t[4:]
    return r,l
def winfo(segs):
    stem=next((x for x in segs if 'PREF' not in x['tags'] and 'SUFF' not in x['tags']),segs[0])
    T=set(stem['tags']);allt=[t for x in segs for t in x['tags']]
    pref=[x for x in segs if 'PREF' in x['tags']];suff=[x for x in segs if 'SUFF' in x['tags']]
    d={'pos':stem['pos'],'stem':stem['form'],
       'det':any('DET' in x['tags'] for x in pref),
       'indef':'INDEF' in T,
       'case':next((c for c in ('NOM','ACC','GEN') if c in T),None),
       'adj':'ADJ' in T,'pn':'PN' in T,'dem':'DEM' in T,'pron':'PRON' in T and stem['pos']=='N','rel':'REL' in T,
       'prefP':any(x['pos']=='P' and 'DET' not in x['tags'] and 'CONJ' not in x['tags'] and not any(t in x['tags'] for t in ('EMPH','SUP','FUT','NEG','INTG','VOC','CIRC','PRP')) for x in pref),
       'suffpron':any('PRON' in x['tags'] for x in suff),
       'verb':stem['pos']=='V','perf':'PERF' in T,'impf':'IMPF' in T,'impv':'IMPV' in T,'fam':next((t[4:] for t in T if t.startswith('FAM:')),None),
       'tags':sorted(T-{t for t in T if t.startswith(('ROOT:','LEM:'))})}
    d['root'],d['lem']=root_lem(segs);return d
BN_POS={'N':'বিশেষ্য (ইসম)','V':'ক্রিয়া (ফে\'ল)','P':'অব্যয় (হরফ)'}
def label(d):
    L=[];a=[]
    if d['verb']:
        t='মাযি (অতীত)' if d['perf'] else 'মুযারি\' (বর্তমান/ভবিষ্যৎ)' if d['impf'] else 'আমর (আদেশ)' if d['impv'] else 'ফে\'ল'
        L.append('ফে\'ল — '+t)
    elif d['pos']=='N':
        k='ইসম'
        if d['pn']:k='ইসমে আলাম (নামবাচক)'
        elif d['dem']:k='ইসমে ইশারা'
        elif d['rel']:k='ইসমে মাওসূল'
        elif d['pron']:k='যমীর (সর্বনাম)'
        elif d['adj']:k='সিফাত (বিশেষণ)'
        L.append(k)
        c={'NOM':'মারফূ\'','ACC':'মানসূব','GEN':'মাজরূর'}.get(d['case']);
        if c:L.append(c)
        L.append('মা\'রিফা (আল-যুক্ত)' if d['det'] else 'নাকিরা (তানবীন)' if d['indef'] else '')
    else:
        L.append({'P':'হরফ'}.get(d['pos'],'হরফ'))
        if d['fam']:L.append('ইন্না-গোত্র' if d['fam']=='إِنّ' else 'কানা-গোত্র')
    if d['prefP']:L.append('শুরুতে জার-হরফ যুক্ত')
    if d['suffpron']:L.append('শেষে সর্বনাম যুক্ত')
    return ' · '.join(x for x in L if x)
def relations(ws):
    R=[];n=len(ws)
    def add(typ,ar,fr,to,note=''):R.append({'type':typ,'ar':ar,'from':fr,'to':to,'conf':note})
    for i,w in enumerate(ws):
        d=w['_g']
        if d['prefP'] and d['pos']=='N' and d['case']=='GEN':
            add('জার–মাজরূর (একই শব্দে)','جار ومجرور',[i],[i]);
        if d['pos']=='P' and not d['verb'] and i+1<n and ws[i+1]['_g']['case']=='GEN' and ws[i+1]['_g']['pos']=='N' and d['fam'] is None and ws[i]['_g']['stem'] and 'CONJ' not in d['tags']:
            if 'P' ==d['pos'] and len(d['tags'])<=2 :add('জার–মাজরূর','جار ومجرور',[i],[i+1])
        if d['pos']=='N' and d['suffpron'] and not d['pron'] and not d['verb']:
            add('মুযাফ–মুযাফ ইলাইহি (সর্বনাম)','مضاف ومضاف إليه',[i],[i])
        if i+1<n:
            e=ws[i+1]['_g']
            if d['pos']=='N' and not d['det'] and not d['indef'] and not d['pron'] and not d['dem'] and not d['rel'] and not d['adj'] and not d['pn'] and e['pos']=='N' and e['case']=='GEN' and not e['adj']:
                add('মুযাফ–মুযাফ ইলাইহি','مضاف ومضاف إليه',[i],[i+1])
            if d['pos']=='N' and not d['adj'] and not d['pron'] and not d['dem'] and e['adj'] and d['case'] and d['case']==e['case'] and ((d['det'] and e['det']) or (d['indef'] and e['indef'])):
                add('মাওসূফ–সিফাত','موصوف وصفة',[i],[i+1])
            if d['dem'] and e['pos']=='N' and e['det'] and not e['adj']:
                add('মুশারুন ইলাইহি','اسم إشارة ومشار إليه',[i],[i+1],'সম্ভাব্য')
            if d['verb'] and not d['suffpron'] and e['pos']=='N' and e['case']=='NOM' and not e['adj'] and not e['pron']:
                add('ফে\'ল–ফা\'ইল','فعل وفاعل',[i],[i+1],'সম্ভাব্য')
            if d['verb'] and e['pos']=='N' and e['case']=='ACC' and not e['adj'] and not e['pron']:
                add('ফে\'ল–মাফ\'ঊল বিহি','فعل ومفعول به',[i],[i+1],'সম্ভাব্য')
            if d['fam']=='إِنّ' and e['pos']=='N' and e['case']=='ACC':
                add('ইন্না–ইসমুহা','إن واسمها',[i],[i+1],'সম্ভাব্য')
    return R
# ---- WBW + translations
db=sqlite3.connect(f'{SRC}/Word-By-Word-Quran-Android/app/src/main/assets/databases/wordbyword.db')
wbw=collections.defaultdict(dict)
for s,v,i,ar,bn,en in db.execute('select surah_id,verse_id,words_id,words_ar,translate_bn,translate_en from bywords order by surah_id,verse_id,words_id'):wbw[(s,v)][i]=(ar,bn or '',en or '')
def tr(f):
    d=json.load(open(f'{SRC}/quran-json/data/quranenc/{f}.json',encoding='utf8'));return {(int(x['chapter']),int(x['verse'])):x['text'] for k in d for x in d[k]}
TBN,TEN=tr('bengali_zakaria'),tr('english_saheeh')
def strip_end(t):return re.sub(r'\s*[\u0660-\u0669\u06F0-\u06F9]+\s*$','',t).strip()
def clean_en(t):return t.strip()
# ---- pages
os.makedirs(f'{OUT}/pages',exist_ok=True);idx=[]
SN=json.load(open(f'{SRC}/quran-json/data/tanzil/chapters.json',encoding='utf8')) if os.path.exists(f'{SRC}/quran-json/data/tanzil/chapters.json') else None
for pg in range(1,605):
    P=json.load(open(f'{SRC}/mushaf-layout/mushaf/QPC1/page-{pg:03d}.json',encoding='utf8'))
    lines=[];ay=collections.OrderedDict()
    for L in P['lines']:
        o={'n':L['line'],'t':L['type']}
        if L['type']=='surah-header':o['text']=L.get('text');o['surah']=int(L['surah'])
        elif L['type']=='text':
            o['text']=L['text'];o['range']=L.get('verseRange')
            for w in L.get('words',[]):
                s,a,wi=map(int,w['location'].split(':'));ay.setdefault((s,a),[]).append(wi)
        lines.append(o)
    ayahs=[]
    for (s,a),wl in ay.items():
        total=len(wbw[(s,a)]);segs=[mor[(s,a,i)] for i in range(1,total+1)]
        allw=[]
        for i in range(1,total+1):
            ar,bn,en=wbw[(s,a)][i];g=winfo(mor[(s,a,i)]) if mor.get((s,a,i)) else None
            allw.append({'i':i,'ar':ar,'bn':bn.strip(),'en':en.strip(),'_g':g})
        ok=all(x['_g'] for x in allw)
        if ok:
            R=relations(allw)
            for r in R:
                m_bn=' + '.join(allw[k]['bn'] for k in sorted(set(r['from']+r['to'])));m_en=' + '.join(allw[k]['en'] for k in sorted(set(r['from']+r['to'])))
                r['bn']=m_bn;r['en']=m_en;r['from']=[allw[k]['i'] for k in r['from']];r['to']=[allw[k]['i'] for k in r['to']]
        else:R=[]
        ws=set(wl);words=[]
        for x in allw:
            if x['i'] in ws or (x['i']==total and total==len(ws)-0 and False):
                g=x['_g'];w={'i':x['i'],'ar':x['ar'],'bn':x['bn'],'en':x['en']}
                if g:w['gr']=label(g);w['root']=g['root'];w['lem']=g['lem'];w['tags']=g['tags']
                words.append(w)
        have=sorted(ws);first=min(have)==1;last=max(have)>=total
        ayahs.append({'s':s,'a':a,'part':'full' if first and last else 'start' if first else 'end' if last else 'mid','words':words,'trBn':TBN.get((s,a),''),'trEn':TEN.get((s,a),''),'rel':[r for r in R if all(k in ws for k in r['from']+r['to'])]})
    json.dump({'page':pg,'lines':lines,'ayahs':ayahs},open(f'{OUT}/pages/{pg:03d}.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
    idx.append({'page':pg,'from':[ayahs[0]['s'],ayahs[0]['a']],'to':[ayahs[-1]['s'],ayahs[-1]['a']]})
json.dump(idx,open(f'{OUT}/index.json','w'),separators=(',',':'))
print('pages',len(idx))
