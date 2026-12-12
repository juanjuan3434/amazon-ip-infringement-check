from PIL import Image, ImageDraw
import sys
# usage: mont.py "a.png,b.png" out.png cols thumb_px
names=sys.argv[1].split(','); out=sys.argv[2]; cols=int(sys.argv[3]); T=int(sys.argv[4]) if len(sys.argv)>4 else 520
ims=[]
for n in names:
    im=Image.open(n).convert('RGB'); im.thumbnail((T,T)); ims.append((n,im))
cw=max(i.width for _,i in ims)+10; ch=max(i.height for _,i in ims)+40
rows=(len(ims)+cols-1)//cols
sheet=Image.new('RGB',(cw*cols,ch*rows),(255,255,255)); d=ImageDraw.Draw(sheet)
for k,(n,im) in enumerate(ims):
    r,c=divmod(k,cols); x=c*cw; y=r*ch
    d.text((x+6,y+6), n, fill=(200,0,0)); sheet.paste(im,(x+5,y+30))
sheet.save(out); print(out, sheet.size)
