#!/usr/bin/env python3
# MASAQ (হাতে-যাচাই করা ই'রাব) পেজ-ডেটায় যোগ করে এবং সম্পর্কগুলো তা থেকে বানায়।
# উৎস: MASAQ.csv + MASAQ.db (SRC/ এ), CC BY 3.0, Sawalha et al., Univ. of Jordan.
import csv,json,sqlite3,collections,os,glob
SRC=os.environ.get('SRC','/home/claude/src')
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data')
db=sqlite3.connect(f'{SRC}/MASAQ.db')
ROLE_AR={t:(e,a) for t,e,a in db.execute('select Tag,Desc_Eng,Desc_Ar from Syntactic_Role')}
CASE_AR={t:a for t,e,a in db.execute('select Tag,Desc_Eng,Desc_Ar from case_mood')}
MK_AR={t:a for t,e,a in db.execute('select Tag,Desc_Eng,Desc_Ar from Case_Mood_Marker')}
PH_AR={t:a for t,e,a in db.execute('select Tag,Desc_Eng,Desc_Ar from Phrase')}
ROLE_BN={'PREP':'জার (অব্যয়)','PREP_OBJ':'মাজরূর','GEN_CONS':'মুযাফ ইলাইহি','NOUN_CONS':'মুযাফ','AGNT':'ফা\'ইল','PASS_SUBJ':'নায়িবে ফা\'ইল','OBJ':'মাফ\'ঊল বিহি','COGN':'মাফ\'ঊল মুতলাক','PURP':'মাফ\'ঊল লি-আজলিহি','COMIT':'মাফ\'ঊল মা\'আহু','CIRCUM':'হাল','ACC_SPECIF':'তামইয','ADJ':'নাত/সিফাত','APPOS':'বদল','INTENCIF':'তাকীদ','CONJ':'হরফে আতফ','CONJ_N':'মা\'তূফ','SUBJ':'মুবতাদা','SUBJ_DELA':'মুবতাদা মুআখখার','PRED':'খবর','ANNUL_PART':'হরফে নাসিখ (ইন্না ও বোনেরা)','SUBJ_COP_PART':'ইসমে ইন্না','PART_COP_PRED':'খবরে ইন্না','SUBJ_COP_V':'ইসমে কানা','V_COP_PRED':'খবরে কানা','VOC':'মুনাদা','VOC_PART':'হরফে নিদা','PV':'ফে\'লে মাযি','IV':'ফে\'লে মুযারি\'','CV':'ফে\'লে আমর','PV_PASS':'ফে\'লে মাযি মাজহূল','IV_PASS':'ফে\'লে মুযারি\' মাজহূল','PV_COP':'কানা-জাতীয় ফে\'ল (মাযি)','IV_COP':'কানা-জাতীয় ফে\'ল (মুযারি\')','REL_PRON':'ইসমে মাওসূল','CLAUS_REL':'সিলাতুল মাওসূল','COND_SUBO':'ফে\'লুশ শর্ত','COND_MAIN':'জাওয়াবুশ শর্ত','PART_CONDITION':'হরফে শর্ত','NEG':'নাফী (না-বোধক)','NEG_PROH':'নাহী (নিষেধ)','EXCP':'মুস্তাসনা','PART_EXCEPT':'হরফে ইস্তিসনা','ADV_TIME':'যারফে যামান','ADV_PLCE':'যারফে মাকান','NON_INFLECT':'হরফ (আমিল নয়)','COMPL':'হরফে মাসদারী','SUBJUNC_PART':'হরফে নাসব','PART_JUSSIVE':'হরফে জযম','PART_INTERROG':'হরফে ইস্তিফহাম','EXPLET':'ই\'রাবে স্থান নেই','DISJ_PRON':'যমীরে ফাসল','DEM_GEN':'ইসমে ইশারা (মাজরূর)','ACRON':'হুরূফে মুকাত্তা\'আত','CERT_PART':'হরফে তাহকীক','SUBOR_CONJ':'হরফে মাসদারী ও নাসব','NEG_CAT':'লা নাফিয়া লিল-জিনস','SUBJ_NEG_CAT':'ইসমে লা','NEG_CAT_PRED':'খবরে লা','NEG_MAA':'মা (লাইসা-এর মতো)'}
CASE_BN={'NOMINATIVE':'মারফূ\'','ACCUSATIVE':'মানসূব','GENITIVE':'মাজরূর','JUSSIVE':'মাজযূম','INVARIABLE':'মাবনী'}
MK_BN={'SUKUN':'সুকূন','DHAMMA':'যাম্মা','FATHA':'ফাতহা','FATHA_DIPTOTE':'ফাতহা (গাইরে মুনসারিফ)','KASRA':'কাসরা','ALIF':'আলিফ','WAW':'ওয়াও','YAA':'ইয়া','NUN':'নূন থাকা','DEL_NUN':'নূন পড়ে যাওয়া','DEL_VOWEL':'হরফে ইল্লা পড়ে যাওয়া','IMP_KASRA':'কাসরা (উহ্য)','IMP_DHAMMA':'যাম্মা (উহ্য)','IMP_FATHA':'ফাতহা (উহ্য)'}
M=collections.defaultdict(lambda:collections.defaultdict(list))
for r in csv.DictReader(open(f'{SRC}/MASAQ.csv',encoding='utf-8-sig')):
    M[(int(r['Sura_No']),int(r['Verse_No']))][int(r['Word_No'])].append(r)
VERBS={'PV','IV','CV','PV_PASS','IV_PASS','PV_COP','IV_COP','CV_COP'}
def seg_item(r):
    role=r['Syntactic_Role'];case=r['Case_Mood']
    if not role and not case:return None
    it={'t':r['Segmented_Word'],'role':role}
    if role:it['r']=ROLE_AR.get(role,('',''))[1];it['rb']=ROLE_BN.get(role,'')
    if case:it['c']=CASE_AR.get(case,'');it['cb']=CASE_BN.get(case,'')
    mk=r['Case_Mood_Marker']
    if mk:it['m']=MK_AR.get(mk,'');it['mb']=MK_BN.get(mk,'')
    if r['Possessive_Construct']=='CONSTRUCT':it['k']=1
    if r['Morph_Type']=='Other_i3rab':it['o']=1
    if r['Phrase']:it['ph']=PH_AR.get(r['Phrase'],'')
    if r['Phrasal_Function']:it['pf']=ROLE_AR.get(r['Phrasal_Function'],('',''))[1];it['pfb']=ROLE_BN.get(r['Phrasal_Function'],'')
    return it
def main_seg(segs):
    st=[x for x in segs if x['Morph_Type']=='Stem']
    return st[0] if st else segs[0]
def relations(mw,n):
    R=[]
    def add(typ,ar,fr,to,conf=''):R.append({'type':typ,'ar':ar,'from':[fr],'to':[to],'conf':conf})
    roles={i:[x['Syntactic_Role'] for x in mw.get(i,[])] for i in range(1,n+1)}
    stem={i:main_seg(mw[i]) for i in range(1,n+1) if mw.get(i)}
    def srole(i):return stem[i]['Syntactic_Role'] if i in stem else ''
    def prevfind(i,pred,lim=6):
        for j in range(i-1,max(0,i-lim),-1):
            if j in stem and pred(j):return j
    def nextfind(i,pred,lim=6):
        for j in range(i+1,min(n,i+lim)+1):
            if j in stem and pred(j):return j
    for i in range(1,n+1):
        if i not in stem:continue
        segs=mw[i];sr=srole(i)
        # জার–মাজরূর
        if 'PREP' in roles[i]:
            if 'PREP_OBJ' in roles[i]:add('জার–মাজরূর (একই শব্দে)','جار ومجرور',i,i)
            else:
                j=nextfind(i,lambda j:'PREP_OBJ' in roles[j],3)
                if j:add('জার–মাজরূর','جار ومجرور',i,j)
        # মুযাফ–মুযাফ ইলাইহি
        if stem[i]['Possessive_Construct']=='CONSTRUCT':
            if any(x['Syntactic_Role']=='GEN_CONS' and x['Morph_Type']!='Stem' for x in segs):add('মুযাফ–মুযাফ ইলাইহি (সর্বনাম)','مضاف ومضاف إليه',i,i)
            else:
                j=nextfind(i,lambda j:srole(j)=='GEN_CONS',3)
                if j:add('মুযাফ–মুযাফ ইলাইহি','مضاف ومضاف إليه',i,j)
        # ফে'ল-সম্পর্কিত
        if sr in VERBS or any(x['Syntactic_Role'] in VERBS for x in segs):
            for x in segs:
                if x['Morph_Type']!='Stem' and x['Syntactic_Role']=='AGNT':add('ফে\'ল–ফা\'ইল (যুক্ত সর্বনাম)','فعل وفاعل',i,i)
                if x['Morph_Type']!='Stem' and x['Syntactic_Role']=='OBJ':add('ফে\'ল–মাফ\'ঊল বিহি (যুক্ত সর্বনাম)','فعل ومفعول به',i,i)
        # নির্ভরশীল ভূমিকা → ফে'ল
        for role,typ,ar in (('AGNT','ফে\'ল–ফা\'ইল','فعل وفاعل'),('OBJ','ফে\'ল–মাফ\'ঊল বিহি','فعل ومفعول به'),('PASS_SUBJ','ফে\'ল–নায়িবে ফা\'ইল','فعل ونائب فاعل'),('CIRCUM','ফে\'ল–হাল','فعل وحال'),('COGN','ফে\'ল–মাফ\'ঊল মুতলাক','فعل ومفعول مطلق'),('PURP','ফে\'ল–মাফ\'ঊল লি-আজলিহি','فعل ومفعول لأجله')):
            if sr==role:
                j=prevfind(i,lambda j:srole(j) in VERBS)
                if j:add(typ,ar,j,i,'সম্ভাব্য')
        if sr=='ADJ':
            j=prevfind(i,lambda j:srole(j)!='ADJ' and stem[j]['Morph_Tag'].startswith('NOUN') and stem[j]['Case_Mood']==stem[i]['Case_Mood'])
            if j:add('মাওসূফ–সিফাত','موصوف وصفة',j,i,'সম্ভাব্য')
        if sr=='APPOS':
            j=prevfind(i,lambda j:srole(j)!='APPOS' and stem[j]['Case_Mood']==stem[i]['Case_Mood'] and stem[j]['Morph_Tag'].startswith('NOUN'))
            if j:add('মুবদাল মিনহু–বদল','مبدل منه وبدل',j,i,'সম্ভাব্য')
        if sr=='INTENCIF':
            j=prevfind(i,lambda j:stem[j]['Case_Mood']==stem[i]['Case_Mood'])
            if j:add('মুআক্কাদ–তাকীদ','مؤكد وتوكيد',j,i,'সম্ভাব্য')
        if sr=='ACC_SPECIF':
            j=prevfind(i,lambda j:True,3)
            if j:add('তামইয','تمييز',j,i,'সম্ভাব্য')
        if sr=='CONJ_N':
            j=prevfind(i,lambda j:srole(j)!='CONJ' and stem[j]['Case_Mood']==stem[i]['Case_Mood'])
            if j:add('মা\'তূফ আলাইহি–মা\'তূফ','معطوف ومعطوف عليه',j,i,'সম্ভাব্য')
        if sr in('SUBJ','SUBJ_DELA'):
            j=nextfind(i,lambda j:srole(j)=='PRED',6) or prevfind(i,lambda j:srole(j)=='PRED',6)
            if j:add('মুবতাদা–খবর','مبتدأ وخبر',i,j,'সম্ভাব্য')
        if sr=='ANNUL_PART':
            j=nextfind(i,lambda j:srole(j)=='SUBJ_COP_PART',4)
            if j:add('ইন্না–ইসমুহা','إن واسمها',i,j,'সম্ভাব্য')
        if sr=='PART_COP_PRED':
            j=prevfind(i,lambda j:srole(j)=='SUBJ_COP_PART',8)
            if j:add('ইসমে ইন্না–খবর','اسم إن وخبرها',j,i,'সম্ভাব্য')
        if sr=='SUBJ_COP_V':
            j=prevfind(i,lambda j:'_COP' in srole(j) and srole(j) in VERBS,3)
            if j:add('কানা–ইসমুহা','كان واسمها',j,i,'সম্ভাব্য')
        if sr=='V_COP_PRED':
            j=prevfind(i,lambda j:srole(j)=='SUBJ_COP_V',8)
            if j:add('ইসমে কানা–খবর','اسم كان وخبرها',j,i,'সম্ভাব্য')
        if sr=='REL_PRON':
            j=nextfind(i,lambda j:srole(j)=='CLAUS_REL' or mw[j][0]['Phrase']=='NON_GOV_REL_CLS',6)
            if j:add('মাওসূল–সিলা','اسم موصول وصلة',i,j,'সম্ভাব্য')
    return R
files=sorted(glob.glob(f'{D}/pages/*.json'));skipped=set();nir=0
for f in files:
    p=json.load(open(f,encoding='utf8'))
    for a in p['ayahs']:
        k=(a['s'],a['a']);mw=M[k];n=max(mw) if mw else 0
        maxw=max(w['i'] for w in a['words'])
        if not mw or (a['part'] in('full','end') and n!=maxw) or n<maxw:
            skipped.add(k);a['irab']='unverified';continue
        by={w['i']:w for w in a['words']}
        for i,w in by.items():
            its=[it for it in (seg_item(r) for r in mw[i]) if it]
            if its:w['ir']=its;nir+=1
        R=relations(mw,n)
        for r in R:
            ids=sorted(set(r['from']+r['to']))
            r['bn']=' + '.join(by[x]['bn'] for x in ids if x in by);r['en']=' + '.join(by[x]['en'] for x in ids if x in by)
        a['rel']=[r for r in R if all(x in by for x in r['from']+r['to'])]
        a['irab']='masaq'
    json.dump(p,open(f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print('words with i\'rab:',nir,'| skipped verses:',len(skipped),sorted(skipped))
