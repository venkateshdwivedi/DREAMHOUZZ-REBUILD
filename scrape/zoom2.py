from PIL import Image
a=Image.open('raw/partners.jpg').convert('RGB'); a.thumbnail((1100,400))
b=Image.open('raw/logo-dark.png').convert('RGBA')
c=Image.open('raw/logo-light.png').convert('RGBA')
out=Image.new('RGB',(1100, a.height+120+10),(60,60,60))
out.paste(a,(0,0))
bg=Image.new('RGB',(550,110),(245,240,232)); bg.paste(b,(20,10),b); out.paste(bg,(0,a.height+10))
bg2=Image.new('RGB',(550,110),(26,26,26)); bg2.paste(c,(20,20),c); out.paste(bg2,(550,a.height+10))
out.save('scrape/zoom2.png'); print(out.size)
