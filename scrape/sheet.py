from PIL import Image, ImageDraw
import os,glob
files=sorted(glob.glob('raw/*'))
info=[]
for f in files:
    try:
        im=Image.open(f); info.append((f,im.size,im.mode))
    except Exception as e: info.append((f,'ERR',str(e)))
for f,s,m in info: print(os.path.basename(f), s, m)
photos=[f for f,s,m in info if s!='ERR' and not any(k in f for k in ('logo','favicon','partners'))]
cols=6; tw,th=260,195
rows=(len(photos)+cols-1)//cols
sheet=Image.new('RGB',(cols*tw,rows*(th+18)),(20,20,20))
d=ImageDraw.Draw(sheet)
for i,f in enumerate(photos):
    im=Image.open(f).convert('RGB'); im.thumbnail((tw,th))
    x=(i%cols)*tw; y=(i//cols)*(th+18)
    sheet.paste(im,(x+(tw-im.width)//2,y+(th-im.height)//2))
    d.text((x+4,y+th+3), os.path.basename(f), fill=(230,200,120))
sheet.save('scrape/sheet.png')
print('sheet',sheet.size,len(photos))
