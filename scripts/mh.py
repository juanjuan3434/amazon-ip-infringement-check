from PIL import Image, ImageDraw
import sys
# usage: mh.py "a.png,b.png" out.png H   -> place side by side, all scaled to height H
names=sys.argv[1].split(','); out=sys.argv[2]; H=int(sys.argv[3]) if len(sys.argv)>3 else 760
ims=[]
for n in names:
    im=Image.open(n).convert('RGB')
    w=max(1,int(im.width*H/im.height))
    ims.append((n, im.resize((w,H), Image.LANCZOS)))
W=sum(i.width for _,i in ims)+14*len(ims)+14
sheet=Image.new('RGB',(W,H+44),(255,255,255)); d=ImageDraw.Draw(sheet)
x=14
for n,im in ims:
    d.text((x+2,4), n, fill=(200,0,0))
    sheet.paste(im,(x,34)); x+=im.width+14
sheet.save(out); print(out, sheet.size)
