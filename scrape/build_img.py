from PIL import Image
import os

def load(n):
    im=Image.open('raw/'+n)
    return im.convert('RGBA') if im.mode in ('P','RGBA','LA') and 'logo' in n else im.convert('RGB')

def crop_ar(im, ar):
    w,h=im.size; cur=w/h
    if cur>ar:
        nw=int(h*ar); x=(w-nw)//2; im=im.crop((x,0,x+nw,h))
    else:
        nh=int(w/ar); y=int((h-nh)*0.42); im=im.crop((0,y,w,y+nh))
    return im

def out(src,name,W,ar,q=80,box=None,focus=0.42):
    im=Image.open('raw/'+src).convert('RGB')
    if box: im=im.crop(box)
    w,h=im.size; cur=w/h
    if cur>ar:
        nw=int(round(h*ar)); x=(w-nw)//2; im=im.crop((x,0,x+nw,h))
    else:
        nh=int(round(w/ar)); y=int((h-nh)*focus); im=im.crop((0,y,w,y+nh))
    H=int(round(W/ar))
    im=im.resize((W,H), Image.LANCZOS)
    im.save('img/%s.webp'%name,'WEBP',quality=q,method=6)
    print('%-26s %dx%d  %5.0f KB'%(name,W,H,os.path.getsize('img/%s.webp'%name)/1024))
    return (W,H)

# hero
out('srinivas-5.jpg','hero',1800,16/9,82)
# og image (jpg)
im=Image.open('raw/srinivas-5.jpg').convert('RGB')
w,h=im.size; nh=int(w/(1200/630)); im2=im.crop((0,int((h-nh)*.35),w,int((h-nh)*.35)+nh)).resize((1200,630),Image.LANCZOS)
im2.save('img/og-image.jpg','JPEG',quality=84,optimize=True)
print('og-image 1200x630 %.0f KB'%(os.path.getsize('img/og-image.jpg')/1024))

# gallery — varied sizes, real photos get the space
G=[
 # src, name, width, aspect
 ('srinivas-9.jpg','p-srinivas-kitchen',1200,3/2),
 ('srinivas-2.jpg','p-srinivas-living',1200,3/2),
 ('srinivas-7.jpg','p-srinivas-wardrobe',800,3/4),
 ('srinivas-3.jpg','p-srinivas-bedroom',800,1/1),
 ('srinivas-4.jpg','p-srinivas-foyer',700,3/4),
 ('srinivas-1.jpg','p-srinivas-bed2',800,4/3),
 ('srinivas-8.jpg','p-srinivas-sofa',900,4/3),
 ('sunil-1.jpg','p-sunil-tv',800,3/4),
 ('sunil-2.jpg','p-sunil-wardrobe',700,3/4),
 ('mohan-kitchen.png','p-mohan',1000,16/9),
 ('jayakrishna-living.jpg','p-jayakrishna',1000,16/9),
 ('mahadevan-wardrobe.png','p-mahadevan',800,16/9),
 ('sudarshan-kitchen.png','p-sudarshan',800,16/9),
 ('vinayak-3.png','p-vinayak',1000,16/9),
 ('lakshmi-brigade.jpeg','p-lakshmi-brigade',800,16/9),
 ('lakshmi-sliding.jpg','p-lakshmi-sliding',800,4/3),
 ('tv-unit.png','p-tv-unit',900,16/9),
]
for s,n,W,ar in G: out(s,n,W,ar)

# Pooja Singh — crop out the identifiable child (left 42% of frame)
pi=Image.open('raw/pooja-concorde.jpg'); pw,ph=pi.size
out('pooja-concorde.jpg','p-pooja',700,3/4,box=(0,0,int(pw*0.42),ph))

# team
out('team.jpg','team',700,4/5,focus=0.15)

# logos: white variant as-is, charcoal variant recoloured from alpha
for src,name in (('logo-light.png','logo-light'),):
    im=Image.open('raw/'+src).convert('RGBA'); im.save('img/%s.png'%name)
    print(name, im.size)
src=Image.open('raw/logo-dark.png').convert('RGBA')
a=src.split()[3]
dark=Image.new('RGBA',src.size,(26,26,26,0)); dark.putalpha(a)
dark.save('img/logo-charcoal.png'); print('logo-charcoal',dark.size)
white=Image.new('RGBA',src.size,(245,240,232,0)); white.putalpha(a)
white.save('img/logo-cream.png'); print('logo-cream',white.size)

# favicon
Image.open('raw/favicon.png').convert('RGBA').save('img/favicon.png')

# partner logos -> trimmed greyscale PNG with transparent-ish white
for n in ['hettich','hafele','ebco','merino','aristo','greenlam']:
    im=Image.open('raw/partner-%s.png'%n).convert('L')
    W=420; H=int(round(im.height*W/im.width))
    im=im.resize((W,H),Image.LANCZOS)
    im.convert('RGB').save('img/partner-%s.webp'%n,'WEBP',quality=88,method=6)
    print('partner-%s %dx%d'%(n,W,H))
