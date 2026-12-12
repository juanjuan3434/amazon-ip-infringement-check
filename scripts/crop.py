from PIL import Image
import sys
src,out=sys.argv[1],sys.argv[2]
box=[float(x) for x in sys.argv[3].split(',')]
sc=float(sys.argv[4]) if len(sys.argv)>4 else 2.0
im=Image.open(src).convert('RGB'); W,H=im.size
b=(int(box[0]*W),int(box[1]*H),int(box[2]*W),int(box[3]*H))
c=im.crop(b); c=c.resize((int(c.width*sc),int(c.height*sc)), Image.LANCZOS); c.save(out); print(out,c.size)
