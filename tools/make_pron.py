#!/usr/bin/env python3
# ইংরেজি শব্দার্থের বাংলা উচ্চারণ: CMUdict (খোলা, BSD) -> বাংলা বর্ণ। আনুমানিক, বাংলা-ভাষীর পড়ার সুবিধার জন্য।
import json,glob,re,collections,os
import cmudict
D=cmudict.dict()
ROOT=os.path.join(os.path.dirname(__file__),'..')
CON={'B':'ব','CH':'চ','D':'ড','DH':'দ','F':'ফ','G':'গ','HH':'হ','JH':'জ','K':'ক','L':'ল','M':'ম','N':'ন','P':'প','R':'র','S':'স','SH':'শ','T':'ট','TH':'থ','V':'ভ','W':'ওয়','Y':'ইয়','Z':'জ','ZH':'জ'}
VI={'AA':'আ','AE':'অ্যা','AH':'আ','AO':'অ','AW':'আউ','AY':'আই','EH':'এ','ER':'আর','EY':'এই','IH':'ই','IY':'ই','OW':'ও','OY':'অয়','UH':'উ','UW':'উ'}
VS={'AA':'া','AE':'্যা','AH':'া','AO':'','AW':'াউ','AY':'াই','EH':'ে','ER':'ার','EY':'েই','IH':'ি','IY':'ী','OW':'ো','OY':'য়','UH':'ু','UW':'ু'}
VS['IY']='ি'
def conv(ph):
    st=[re.sub(r'\d','',p) for p in ph];o='';prevC=False;n=len(st)
    for i,p in enumerate(st):
        first=i==0;last=i==n-1
        if p in VI:
            if p=='AH' and ph[i][-1]=='0' and not first and not last:
                prevC=False;continue          # মাঝের দুর্বল স্বর: অন্তর্নিহিত অ
            if p=='ER' and not last and st[i+1] not in VI:
                o+=('ার্' if prevC else 'আর্');prevC=False;continue
            o+=VS[p] if prevC else VI[p];prevC=False
        elif p=='NG':
            o+='ং';prevC=False
        else:
            if p=='Z' and last:p='S'
            if prevC:o+='্'
            o+=CON[p];prevC=True
    return o
ZKEEP={'is','was','as','his','has','does','these','those','trees','ease','please','because','whose','use','lose','choose','praise','raise','rose','close','noise','wise','arise','advise','is','ours','yours','hers','theirs','gives','lives','loves','goes','knows'}
def pron(w):
    r=conv(D[w][0])
    if w in ZKEEP and r.endswith('স'):r=r[:-1]+'জ'
    return r
MAN={'quran':'কুরআন','surah':'সূরা','surahs':'সূরাসমূহ','shaitaan':'শাইতান','sulaiman':'সুলাইমান','dawood':'দাউদ','jinn':'জিন','maryam':'মারইয়াম','taurat':'তাওরাত','nuh':'নূহ','yaqub':'ইয়াকুব','firaun':'ফিরাউন','iblees':'ইবলীস','zakah':'যাকাত','verily':'ভেরিলি','muslimen':'মুসলিমীন','tubba':'তুব্বা','ance':'আন্স','spathe':'স্পেদ','vicegerent':'ভাইসজেরেন্ট'}

MAN.update({'aad':'আদ','aazar':'আযর','abased':'অবনমিত','acceptor':'অ্যাক্সেপ্টার','ain':'আইন','alif':'আলিফ','aqsa':'আকসা','aright':'আরাইট','ayub':'আইয়ুব','ayyub':'আইয়ুব','baal':'বাআল','badr':'বদর','bahirah':'বাহীরা','bakkah':'বাক্কা','beautified':'বিউটিফাইড','bestowal':'বেস্টোয়াল','blameworthy':'ব্লেমওয়ার্দি','bondman':'বন্ডম্যান','bondwoman':'বন্ডউওম্যান','canopies':'ক্যানোপিস','circumambulate':'সার্কামবুলেট','cloven':'ক্লোভেন','darknessess':'ডার্কনেসেস','dawud':'দাউদ','declar':'ডিক্লেয়ার','deniers':'ডিনায়ার্স','deviator':'ডিভিয়েটর','deviators':'ডিভিয়েটরস','dhul':'যুল','dhun':'যুন','distressful':'ডিসট্রেসফুল','envier':'এনভিয়ার','envies':'এনভিজ','expiation':'এক্সপিয়েশন','falsifiers':'ফালসিফায়ার্স','forbearing':'ফরবেয়ারিং','forelegs':'ফোরলেগস','forelock':'ফোরলক','forelocks':'ফোরলকস','forenoon':'ফোরনুন','fornicator':'ফর্নিকেটর','fornicatress':'ফর্নিকেট্রেস','greediness':'গ্রিডিনেস','hami':'হামী','haraam':'হারাম','harun':'হারূন','harut':'হারূত','haughtiness':'হটিনেস','heedless':'হিডলেস','heedlessness':'হিডলেসনেস','hunain':'হুনাইন','iblis':'ইবলীস','idris':'ইদরীস','ihram':'ইহরাম','illiyin':'ইল্লিয়্যীন','illiyun':'ইল্লিয়্যূন','immoralities':'ইমোরালিটিজ','importunity':'ইম্পোরটিউনিটি','imran':'ইমরান','injeel':'ইনজীল','intercessor':'ইন্টারসেসর','intercessors':'ইন্টারসেসরস','intoxicant':'ইনটক্সিক্যান্ট','intoxicants':'ইনটক্সিক্যান্টস','ir':'ইর','iram':'ইরাম','jalut':'জালূত','jibreel':'জিবরীল','kaaf':'কাফ','kabah':'কা\'বা','kauthar':'কাওসার','kifl':'কিফল','laam':'লাম','lahab':'লাহাব','lashe':'লাশে','lote':'লোট','luqman':'লুকমান','lut':'লূত','madinah':'মাদীনা','madyan':'মাদইয়ান','magnificence':'ম্যাগনিফিসেন্স','majuj':'মাজুজ','majus':'মাজুস','makkah':'মক্কা','marut':'মারূত','masajid':'মাসাজিদ','masjid':'মসজিদ','meekael':'মীকাঈল','meem':'মীম','monotheist':'মনোথিইস্ট','mown':'মোন','outspread':'আউটস্প্রেড','polytheist':'পলিথিইস্ট','polytheists':'পলিথিইস্টস','postmenopausal':'পোস্টমেনোপজাল','prophethood':'প্রফেটহুড','purifies':'পিউরিফাইজ','purulence':'পিউরুলেন্স','qaaf':'কাফ','qaf':'কাফ','qarnain':'কারনাইন','qarun':'কারূন','quadruped':'কোয়াড্রুপেড','quraish':'কুরাইশ','ramadhaan':'রমযান','sabians':'সাবিয়ান্স','saibah':'সাইবা','salih':'সালিহ','salsabil':'সালসাবীল','samiri':'সামিরী','shuaib':'শু\'আইব','sijjin':'সিজ্জীন','similitude':'সিমিলিটিউড','similitudes':'সিমিলিটিউডস','smite':'স্মাইট','spadix':'স্পেডিক্স','straitened':'স্ট্রেইটেন্ড','straitens':'স্ট্রেইটেনস','subjugator':'সাবজুগেটর','subjugators':'সাবজুগেটরস','supplicate':'সাপ্লিকেট','supplication':'সাপ্লিকেশন','suwa':'সুওয়া','talut':'তালূত','tasneem':'তাসনীম','testator':'টেস্টেটর','thamud':'সামূদ','therefrom':'দেয়ারফ্রম','therewith':'দেয়ারউইথ','thornless':'থর্নলেস','thunderclaps':'থান্ডারক্ল্যাপস','tur':'তূর','tuwa':'তুওয়া','uff':'উফ','umrah':'উমরা','unapparent':'আনঅ্যাপারেন্ট','unblessed':'আনব্লেসড','unchaste':'আনচেস্ট','uncleanliness':'আনক্লিনলিনেস','unclothed':'আনক্লোদড','unlettered':'আনলেটার্ড','untended':'আনটেন্ডেড','untwisted':'আনটুইস্টেড','untwists':'আনটুইস্টস','unzurna':'আনযুরনা','uzair':'উযাইর','wasilah':'ওয়াসীলা','wayfarer':'ওয়েফেয়ারার','wayfarers':'ওয়েফেয়ারার্স','yaguth':'ইয়াগূছ','yajuj':'ইয়াজুজ','yasa':'ইয়াসা','yasaa':'ইয়াসা','yathrib':'ইয়াছরিব','yauq':'ইয়াঊক','yunus':'ইউনুস','yusuf':'ইউসুফ','zaboor':'যাবূর','zakariya':'যাকারিয়্যা','zaqqum':'যাক্কূম','zihar':'যিহার','beautified':'বিউটিফাইড','deniers':'ডিনায়ার্স','heedless':'হিডলেস','outspread':'আউটস্প্রেড'})
SUF=[('ers','ার্স'),('ing','িং'),('ed','েড'),('er','ার'),('ly','লি'),('ness','নেস'),('es','স'),('s','স'),('d','ড'),('ment','মেন্ট')]
ALT={'ing':'ইং'}
def stem(w):
    if w in D:return pron(w)
    if w in MAN:return MAN[w]
    for s,b in SUF:
        if w.endswith(s) and len(w)-len(s)>=3:
            for st in {w[:-len(s)],w[:-len(s)]+'e',w[:-len(s)-1] if len(w)>len(s)+3 and w[-len(s)-1]==w[-len(s)-2] else None}:
                if st and st in D:
                    return pron(st)+{'ing':'ইং','ed':'ড','ers':'ার্স','er':'ার','es':'স','s':'স','d':'ড','ly':'লি','ness':'নেস','ment':'মেন্ট'}[s]
    return None
# শেষ ভরসা: অক্ষর-ধরে মোটামুটি
L={'a':'া','b':'ব','c':'ক','d':'ড','e':'ে','f':'ফ','g':'গ','h':'হ','i':'ি','j':'জ','k':'ক','l':'ল','m':'ম','n':'ন','o':'ো','p':'প','q':'ক','r':'র','s':'স','t':'ট','u':'ু','v':'ভ','w':'ওয়','x':'ক্স','y':'ি','z':'জ',"'":''}
def crude(w):
    o=''
    for ch in w:o+=L.get(ch,'')
    return o
def main():
    c=collections.Counter()
    for f in glob.glob(ROOT+'/data/pages/*.json'):
        for a in json.load(open(f))['ayahs']:
            for w in a['words']:
                for t in re.findall(r"[A-Za-z']+",w.get('en') or ''):c[t.lower()]+=1
    out={};miss=[]
    for w in sorted(c):
        p=stem(w)
        if p is None:miss.append(w);p=crude(w)
        out[w]=p
    json.dump(out,open(ROOT+'/data/pron.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
    print(len(out),'শব্দ; নিয়ম-ছাড়া',len(miss),miss[:60])

# ===================== দ্বিতীয় সংস্করণ: উন্নত নিয়ম =====================
import unicodedata
def norm(x):
    x=re.sub(r"[’ʿʾʼ`]","'",x)
    x=''.join(c for c in unicodedata.normalize('NFKD',x) if unicodedata.category(c)!='Mn')
    return x.encode('ascii','ignore').decode().lower().strip("'")
STOPS={'P','T','K','M','N','L','W','F'}
def conv2(ph):
    st=[re.sub(r'\d','',p) for p in ph];n=len(st);o='';prevC=False;i=0
    isV=lambda k:0<=k<n and st[k] in VI
    nsyl=sum(1 for p in st if p in VI)
    while i<n:
        p=st[i];first=i==0;last=i==n-1;stress=ph[i][-1] if ph[i][-1].isdigit() else ''
        if p=='W' and i+1<n and st[i+1] in ('IH','IY'):
            o+=('ুই' if prevC else 'উই');prevC=False;i+=2;continue
        if p=='Y' and i+1<n and st[i+1]=='UW':
            o+=('িউ' if prevC else 'ইউ');prevC=False;i+=2;continue
        if p in VI:
            if p=='AH' and stress=='0' and i==1 and not last:
                prevC=False;i+=1;continue
            if p=='AH' and stress=='0' and not first and not last:
                if prevC:o+='ে'
                else:o+='এ'
                prevC=False;i+=1;continue
            if p=='AA' and nsyl==1 and i+1<n and st[i+1] not in ('R',) and not last:
                o+=('' if prevC else 'অ');prevC=False;i+=1;continue
            if p=='AO' and i+1<n and st[i+1]=='R':
                o+=('ো' if prevC else 'ও');prevC=False;i+=1;continue
            if p=='ER' and not last and not isV(i+1):
                o+=('ার্' if prevC else 'আর্');prevC=False;i+=1;continue
            if p=='EY' and last:
                o+=('ে' if prevC else 'এ');prevC=False;i+=1;continue
            o+=VS[p] if prevC else VI[p];prevC=False;i+=1;continue
        if p=='NG':o+='ং';prevC=False;i+=1;continue
        if p=='Z' and last:p='S'
        if prevC:
            prev=st[i-1];nxt_v=isV(i+1)
            join=(not nxt_v) or (prev=='S' and p in STOPS) or (p in ('R','L') and prev not in ('R','L')) or (prev in ('R','L','N','M') and not nxt_v)
            if join:o+='্'
        o+=CON[p];prevC=True;i+=1
    return o
FW={'the':'দ্য','of':'অফ','and':'অ্যান্ড','a':'এ','an':'অ্যান','to':'টু','in':'ইন','is':'ইজ','it':'ইট','that':'দ্যাট','for':'ফর','you':'ইউ','your':'ইয়োর','they':'দে','them':'দেম','their':'দেয়ার','there':'দেয়ার','then':'দেন','than':'দ্যান','this':'দিস','these':'দিজ','those':'দোজ','who':'হু','whom':'হুম','whose':'হুজ','what':'হোয়াট','when':'হোয়েন','which':'হুইচ','where':'হোয়ার','why':'হোয়াই','how':'হাউ','will':'উইল','with':'উইথ','we':'উই','he':'হি','she':'শি','him':'হিম','his':'হিজ','her':'হার','be':'বি','been':'বিন','are':'আর','were':'ওয়ার','was':'ওয়াজ','am':'অ্যাম','have':'হ্যাভ','has':'হ্যাজ','had':'হ্যাড','do':'ডু','does':'ডাজ','did':'ডিড','not':'নট','no':'নো','so':'সো','but':'বাট','if':'ইফ','or':'অর','as':'অ্যাজ','at':'অ্যাট','by':'বাই','on':'অন','from':'ফ্রম','i':'আই','me':'মি','my':'মাই','our':'আওয়ার','us':'আস','all':'অল','one':'ওয়ান','two':'টু','god':'গড','lord':'লর্ড','allah':'আল্লাহ','allahs':'আল্লাহর','o':'ও','said':'সেইড','say':'সে','may':'মে','made':'মেইড','can':'ক্যান','would':'উড','could':'কুড','should':'শুড','shall':'শ্যাল','must':'মাস্ট','upon':'আপন','about':'অ্যাবাউট','over':'ওভার','after':'আফটার','before':'বিফোর','between':'বিটুইন','among':'অ্যামাং','against':'অ্যাগেইনস্ট','until':'আনটিল','whoever':'হুএভার','whatever':'হোয়াটএভার','any':'এনি','every':'এভরি','people':'পিপল','earth':'আর্থ','heavens':'হেভেনস','evil':'ইভিল','great':'গ্রেট','came':'কেইম','give':'গিভ','given':'গিভেন','take':'টেইক','come':'কাম','forth':'ফোর্থ','nay':'নে','indeed':'ইনডিড','surely':'শিওরলি','truth':'ট্রুথ','righteous':'রাইটিয়াস','messenger':'মেসেঞ্জার','messengers':'মেসেঞ্জার্স','punishment':'পানিশমেন্ট','mercy':'মার্সি','merciful':'মার্সিফুল','fear':'ফিয়ার','clear':'ক্লিয়ার','near':'নিয়ার','fire':'ফায়ার','hearts':'হার্টস','book':'বুক','thing':'থিং','bring':'ব্রিং','ask':'আস্ক','return':'রিটার্ন','reward':'রিওয়ার্ড','worship':'ওয়ার্শিপ','ones':'ওয়ানস','mankind':'ম্যানকাইন্ড','themselves':'দেমসেলভস','therein':'দেয়ারইন','besides':'বিসাইডস','certainly':'সার্টেইনলি','signs':'সাইনস','deeds':'ডিডস','created':'ক্রিয়েটেড','revealed':'রিভিলড','used':'ইউজড','way':'ওয়ে','away':'অ্যাওয়ে','down':'ডাউন','out':'আউট','like':'লাইক','life':'লাইফ','only':'ওনলি','while':'হোয়াইল','its':'ইটস','wills':'উইলস','verses':'ভার্সেস','musa':'মূসা','believe':'বিলিভ','believers':'বিলিভার্স','disbelievers':'ডিসবিলিভার্স','disbelieve':'ডিসবিলিভ','day':'ডে','see':'সি','know':'নো','good':'গুড','sent':'সেন্ট','while':'হোয়াইল','whom':'হুম','muhammad':'মুহাম্মাদ','isa':'ঈসা','ibrahim':'ইবরাহীম','ismail':'ইসমাঈল','ishaq':'ইসহাক','harun':'হারূন','jesus':'জিসাস','moses':'মোজেস','abraham':'আব্রাহাম','quran':'কুরআন','islam':'ইসলাম','muslim':'মুসলিম','muslims':'মুসলিমস','paradise':'প্যারাডাইস','hell':'হেল','hellfire':'হেলফায়ার','satan':'শয়তান','shaitan':'শয়তান','angels':'এঞ্জেলস','angel':'এঞ্জেল','prophet':'প্রফেট','prophets':'প্রফেটস','prayer':'প্রেয়ার','entirely':'এনটায়ারলি','especially':'এসপেশিয়ালি','forgiving':'ফরগিভিং','forgive':'ফরগিভ','forgiveness':'ফরগিভনেস','promise':'প্রমিস','promised':'প্রমিসড','guided':'গাইডেড','wrongdoers':'রংডুয়ার্স','prayers':'প্রেয়ার্স','al':'আল','thus':'দাস','null':'নাল','power':'পাওয়ার','hour':'আওয়ার','fire':'ফায়ার','year':'ইয়ার','years':'ইয়ার্স','hear':'হিয়ার','here':'হিয়ার','sufficient':'সাফিশিয়েন্ট','patient':'পেশেন্ট','family':'ফ্যামিলি','able':'এইবল','little':'লিটল','example':'এগজ্যাম্পল','establish':'এস্ট্যাবলিশ','resurrection':'রেজারেকশন','provision':'প্রোভিশন','religion':'রিলিজিয়ন','creation':'ক্রিয়েশন','hereafter':'হিয়ারআফটার','knowledge':'নলেজ','guidance':'গাইডেন্স','gracious':'গ্রেশাস','powerful':'পাওয়ারফুল','painful':'পেইনফুল'}
MAN.update(FW)
_g2p=None
def g2p_word(w):
    global _g2p
    if _g2p is None:
        from g2p_en import G2p;_g2p=G2p()
    ph=[p for p in _g2p(w) if re.match(r'^[A-Z]+\d?$',p)]
    return conv2(ph) if ph else crude(w)
REP=[('আউআর','আওয়ার'),('াউআর','াওয়ার'),('াইআর','ায়ার'),('াইএ','ায়ে'),('ুআর','ুয়ার'),('োআর','োয়ার'),('ইআর','ইয়ার'),('িআল','িয়াল'),('িএ','িয়ে'),('ফেল্','ফুল্'),('াইইং','াইং')]
def post(r,w):
    for a,b in REP:r=r.replace(a,b)
    if w.endswith('ful') and r.endswith('ফেল'):r=r[:-3]+'ফুল'
    if w.endswith('fully') and r.endswith('ফেলি'):r=r[:-4]+'ফুলি'
    return r
def pron2(w):
    r=_pron2(w);return r if w in FW else post(r,w)
def _pron2(w):
    if w in MAN:return MAN[w]
    if w in D:
        r=conv2(D[w][0])
        if w in ZKEEP and r.endswith('স'):r=r[:-1]+'জ'
        return r
    for suf,b in (("'s",'স'),("s'",'স'),('ers','ার্স'),('ing','িং'),('ed','েড'),('er','ার'),('ly','লি'),('ness','নেস'),('es','স'),('s','স'),('d','ড'),('ment','মেন্ট')):
        if w.endswith(suf) and len(w)-len(suf)>=3:
            st=w[:-len(suf)]
            for c in (st,st+'e'):
                if c in MAN:return MAN[c]+b
                if c in D:return pron2(c)+b
    w2=w.replace("'",'')
    if w2 in D:return pron2(w2)
    return g2p_word(w2)
def tokens(text):
    return [t for t in re.findall(r"[a-z']+",norm(text)) if t.strip("'")]
def main():
    c=collections.Counter()
    for f in glob.glob(ROOT+'/data/pages/*.json'):
        for a in json.load(open(f,encoding='utf8'))['ayahs']:
            for w in a['words']:
                for t in tokens(w.get('en') or ''):c[t.strip("'")]+=1
            for t in tokens(a.get('trEn') or ''):c[t.strip("'")]+=1
    out={w:pron2(w) for w in sorted(c) if w}
    json.dump(out,open(ROOT+'/data/pron.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
    print(len(out),'শব্দ')
if __name__=='__main__':main()
