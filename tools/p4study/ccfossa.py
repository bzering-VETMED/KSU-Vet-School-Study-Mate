"""Caudal cranial fossa: clean cranial-floor drawing (no labels) + translucent pink region."""
import sys; sys.path.insert(0,'/home/claude/repo/tools/p4study')
import diagcards as D
from PIL import Image, ImageDraw
OUT='/home/claude/repo/p4-study-photos/img/'
D.make('g15',[],OUT+'_tmp.jpg')
im=Image.open(OUT+'_tmp.jpg').convert('RGBA')
ox,oy=150,300  # DRAW crop origin for g15
P=[(560,745),(620,745),(660,770),(720,830),(745,870),(738,935),(650,965),(575,985),(500,965),(415,935),(408,870),(432,830),(495,770)]
P=[(x-ox,y-oy) for x,y in P]
ov=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
d.polygon(P,fill=(217,79,127,80)); d.line(P+[P[0]],fill=(217,79,127,255),width=4)
Image.alpha_composite(im,ov).convert('RGB').save(OUT+'dg_ccfossa_g15.jpg',quality=92)
import os; os.remove(OUT+'_tmp.jpg')
