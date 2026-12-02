from PIL import Image, ImageDraw
import glob,os
files=sorted(glob.glob('img/p-*.webp'))+['img/hero.webp','img/team.webp']
cols=5; tw,th=300,230
rows=(len(files)+cols-1)//cols
sheet=Image.new('RGB',(cols*tw,rows*(th+18)),(20,20,20)); d=ImageDraw.Draw(sheet)
for i,f in enumerate(files):
    im=Image.open(f).convert('RGB'); im.thumbnail((tw-6,th))
    x=(i%cols)*tw; y=(i//cols)*(th+18)
    sheet.paste(im,(x+(tw-im.width)//2,y+(th-im.height)//2))
    d.text((x+4,y+th+3), os.path.basename(f), fill=(212,168,67))
sheet.save('scrape/sheet2.png'); print(sheet.size,len(files))
