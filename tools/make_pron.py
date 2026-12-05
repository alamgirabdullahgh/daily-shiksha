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
if __name__=='__main__':main()
