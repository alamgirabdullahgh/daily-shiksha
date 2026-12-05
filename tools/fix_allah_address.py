# আল্লাহকে সম্বোধনের "আপনি"-রূপ → "তুমি"-রূপ (শুধু আল্লাহকে বলা অংশে; নবী ﷺ বা মানুষকে নয়)
import json,glob,re,sys
Q=re.compile(r"[‘'](?:[^’']|(?<=[\u0980-\u09FF])'(?=[\u0980-\u09FF]))*[’']")
PR=re.compile(r'আপনি|আপনার|আপনাকে|আপানার')
DUA=re.compile(r'হে (আমাদের|আমার|তোমাদের)? ?(রব|প্রভু)|হে আল্লাহ')
# হাতে বাছাই: (সূরা,আয়াত) -> কোটেশনের কোন অংশ (সূচক-তালিকা; None = সব) যা আল্লাহকে বলা
ALL=None
CUR={(4,118):ALL,(7,16):ALL,(7,17):ALL,(7,156):ALL,(7,173):ALL,(7,189):ALL,(10,22):ALL,(10,86):ALL,
(15,33):ALL,(17,61):ALL,(17,62):ALL,(38,76):ALL,(38,83):ALL,(20,35):ALL,(21,87):ALL,(40,9):ALL,(41,47):ALL,
(54,10):ALL,(71,24):ALL,(23,113):ALL,(3,27):ALL,(5,117):ALL,(5,118):ALL,(5,109):'second',(5,116):'after:তিনি বলবেন',
(2,30):'before:তিনি বলেন',(7,143):'ends'}
# ক্রিয়া: আপনি-রূপ → তুমি-রূপ
V={}
V=dict(করুন='করো',করবেন='করবে',করলেন='করলে',করান='করাও',করাবেন='করাবে',করেছেন='করেছ',করেন='করো',ঘটান='ঘটাও',ছিলেন='ছিলে',
জানতেন='জানতে',জানান='জানাও',জানেন='জানো',দিন='দাও',দিবেন='দিবে',দিলেন='দিলে',দিয়েছিলেন='দিয়েছিলে',দিয়েছেন='দিয়েছ',
দেখান='দেখাও',দেন='দাও',দেবেন='দেবে',নিন='নাও',নিলেন='নিলে',পাঠান='পাঠাও',পাঠালেন='পাঠালে',পাবেন='পাবে',পারতেন='পারতে',
রাখবেন='রাখবে',রাখুন='রাখো',আসুন='এসো',হোন='হও',হন='হও',হবেন='হবে',পারেন='পারো',পেয়েছেন='পেয়েছ')
PRN={'আপনি':'তুমি','আপনিই':'তুমিই','আপনিইতো':'তুমিইতো','আপনার':'তোমার','আপনারই':'তোমারই','আপনাকে':'তোমাকে','আপানার':'তোমার'}
WORD=re.compile(r'[\u0980-\u09FF]+')
def N(w): return w.replace('\u09df','\u09af\u09bc').replace('\u09dc','\u09a1\u09bc').replace('\u09dd','\u09a2\u09bc')
V={N(k):v for k,v in V.items()};PRN={N(k):v for k,v in PRN.items()}
def conv(g):
    out=[];last=0;prev=''
    for m in WORD.finditer(g):
        w=m.group();k=N(w);r=PRN.get(k) or V.get(k) or w
        if k==N('দিন') and re.search(r'র$',prev): r=w   # "কেয়ামতের দিন" ইত্যাদি বিশেষ্য
        out.append(g[last:m.start()]);out.append(r);last=m.end();prev=w
    out.append(g[last:]);return ''.join(out)
# তৃতীয়-পুরুষের সম্মানসূচক ক্রিয়া (আল্লাহকে নয়) — আগের রূপে ফেরত
FIX={(2,129):[('তিলাওয়াত করবে','তিলাওয়াত করবেন'),('শিক্ষা দেবে','শিক্ষা দেবেন'),('পরিশুদ্ধ করবে','পরিশুদ্ধ করবেন')]}

def spans(s,a,t):
    out=[]
    if s==1 and a in(5,6,7): return [(0,len(t))]
    qs=[(m.start(),m.end()) for m in Q.finditer(t)]
    for i,(x,y) in enumerate(qs):
        g=t[x:y]
        if (s,a) in CUR:
            m=CUR[(s,a)]
            if m is None: out.append((x,y))
            elif m=='second' and i==1: out.append((x,y))
            elif m=='ends' and i in(0,len(qs)-1): out.append((x,y))
            elif m.startswith('after:'):
                k=g.find(m[6:]);  # নেস্টেড অংশ: মার্কারের পর থেকে
                if k>=0: out.append((x+k,y))
            elif m.startswith('before:'):
                k=g.find(m[7:])
                out.append((x,x+(k if k>=0 else len(g))))
        elif DUA.search(g): out.append((x,y))
    return out
def pages():
    for f in sorted(glob.glob('data/pages/*.json')):
        yield f,json.load(open(f))
if __name__=='__main__' and 'scan' in sys.argv:
    import collections;c=collections.Counter()
    for f,d in pages():
        for a in d['ayahs']:
            t=a.get('trBn','')
            for x,y in spans(a['s'],a['a'],t):
                for w in re.findall(r'[\u0980-\u09FF]+',t[x:y]):
                    if re.search(r'ন$',w) and len(w)>2: c[w]+=1
    print(' '.join(f'{w}:{n}' for w,n in sorted(c.items())))

if __name__=='__main__' and 'run' in sys.argv:
    n=0;ch=[]
    for f,d in pages():
        dirty=False
        for a in d['ayahs']:
            t=a.get('trBn','')
            if not t: continue
            u=t
            for x,y in sorted(spans(a['s'],a['a'],t),reverse=True):
                u=u[:x]+conv(u[x:y])+u[y:]
            for p,q in FIX.get((a['s'],a['a']),[]): u=u.replace(p,q)
            if u!=t:
                a['trBn']=u;dirty=True;n+=1;ch.append((a['s'],a['a']))
        if dirty: json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':'))
    print('ayahs changed',n)
