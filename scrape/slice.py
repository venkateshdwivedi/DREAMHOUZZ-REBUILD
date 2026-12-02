from PIL import Image
im=Image.open('raw/partners.jpg').convert('RGB')
W,H=im.size; px=im.load()
step=2
colmass=[0]*W
for x in range(W):
    c=0
    for y in range(0,H,step):
        r,g,b=px[x,y]
        if 255-min(r,g,b)>18: c+=1
    colmass[x]=c
cols=[m>2 for m in colmass]
runs=[];s=None
for i,v in enumerate(cols):
    if v and s is None: s=i
    if not v and s is not None:
        if i-s>40: runs.append((s,i))
        s=None
if s is not None: runs.append((s,W))
merged=[]
for r in runs:
    if merged and r[0]-merged[-1][1]<70: merged[-1]=(merged[-1][0],r[1])
    else: merged.append(r)
print('runs',len(merged),merged)
names=['hettich','hafele','ebco','merino','aristo','greenlam']
for i,(x0,x1) in enumerate(merged):
    ys=[y for y in range(H) if any(255-min(px[x,y])>18 for x in range(x0,x1,3))]
    y0,y1=min(ys),max(ys)+1
    pad=12
    crop=im.crop((max(0,x0-pad),max(0,y0-pad),min(W,x1+pad),min(H,y1+pad)))
    n=names[i] if i<len(names) else 'p%d'%i
    crop.save('raw/partner-%s.png'%n); print(n,crop.size)
