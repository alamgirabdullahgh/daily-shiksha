#!/usr/bin/env python3
# বইয়ের গোলাপি সারি খুঁজে কেটে এক ছবিতে: pink_rows.py <pdf> <প্রথম সারি> <শেষ সারি>
import subprocess,sys,numpy as np,glob,os
os.makedirs('/tmp/rows',exist_ok=True)
from PIL import Image,ImageDraw,ImageFont
pdf,first,last=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
subprocess.run(['pdftoppm','-r','110','-png',pdf,'/tmp/rows/p'],check=True)
idx=[]
for pg,f in enumerate(sorted(glob.glob('/tmp/rows/p-*.png')),1):
    im=Image.open(f).convert('RGB');a=np.array(im).astype(int)
    pink=((abs(a[:,:,0]-242)<8)&(abs(a[:,:,1]-220)<8)&(abs(a[:,:,2]-219)<8)).sum(1)>a.shape[1]*.06
    y=0
    while y<len(pink):
        if pink[y]:
            e=y
            while e+1<len(pink) and pink[e+1:e+4].any(): e+=1
            if e-y>8: idx.append((pg,y,e))
            y=e+1
        else:y+=1
print(len(idx),'rows;',len(glob.glob('/tmp/rows/p-*.png')),'pages')
F=sorted(glob.glob('/tmp/rows/p-*.png'));cr=[]
for n in range(first,last):
    pg,y,e=idx[n];im=Image.open(F[pg-1]).convert('RGB');c=im.crop((90,y-2,im.width-90,e+3));b=Image.new('RGB',(c.width+40,c.height+4),'white');b.paste(c,(40,2));ImageDraw.Draw(b).text((4,6),str(n),fill='black');cr.append(b)
S=Image.new('RGB',(cr[0].width,sum(c.height for c in cr)),'white');y=0
for c in cr:S.paste(c,(0,y));y+=c.height
S.save('/tmp/sheet.png');print('/tmp/sheet.png')
