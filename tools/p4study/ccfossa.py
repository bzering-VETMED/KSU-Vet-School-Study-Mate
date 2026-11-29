"""Cranial fossae (rostral / middle / caudal): clean cranial-floor drawing (no labels) + translucent pink region. Approximate borders."""
import sys; sys.path.insert(0,'/home/claude/repo/tools/p4study')
import diagcards as D
from PIL import Image, ImageDraw
OUT='/home/claude/repo/p4-study-photos/img/'
R={'ccfossa':[(560,745),(620,745),(660,770),(720,830),(745,870),(738,935),(650,965),(575,985),(500,965),(415,935),(408,870),(432,830),(495,770)],
   'mcfossa':[(530,642),(630,642),(700,652),(750,690),(768,760),(760,830),(720,830),(660,770),(620,745),(560,745),(495,770),(432,830),(405,830),(395,760),(412,690),(460,652)],
   'rcfossa':[(525,548),(635,548),(690,582),(700,640),(630,642),(530,642),(462,640),(470,582)]}
D.make('g15',[],OUT+'_tmp.jpg')
base=Image.open(OUT+'_tmp.jpg').convert('RGBA'); ox,oy=150,300
for name,P in R.items():
  P=[(x-ox,y-oy) for x,y in P]; ov=Image.new('RGBA',base.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
  d.polygon(P,fill=(217,79,127,80)); d.line(P+[P[0]],fill=(217,79,127,255),width=4)
  Image.alpha_composite(base,ov).convert('RGB').save(OUT+f'dg_{name}_g15.jpg',quality=92)
import os; os.remove(OUT+'_tmp.jpg')
