from PIL import Image
import sys
names=sys.argv[1:]
ims=[Image.open('raw/'+n).convert('RGB') for n in names]
for im in ims: im.thumbnail((760,760))
W=max(i.width for i in ims); H=sum(i.height+6 for i in ims)
out=Image.new('RGB',(W,H),(0,0,0)); y=0
for im in ims: out.paste(im,(0,y)); y+=im.height+6
out.save('scrape/zoom.png'); print(out.size)
