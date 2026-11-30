"""Add Bethany's Exam-4 notebook images (Bold_Terms_4.pdf) as extra cards: pre-lab video stills (caption + green notes hidden)
and Lab 35 red-highlight brain images."""
import sys, subprocess, glob, os
sys.path.insert(0,'/home/claude/repo/tools/p4study'); import vidstill
S='/tmp/claude-0/-home-claude/31594bc3-9d6f-5c02-a55e-32953ff4d455/scratchpad/'
VID={26:{10:'t18',28:'t29'},
 27:{6:'t2',8:'t3',11:'t4',12:'t5',13:'t6',14:'t7',15:'t8',16:'t11',17:'t10',18:'t12',20:'t15',21:'t19',22:'t13',23:'t14',24:'t16',25:'t17',27:'t19',31:'t20'},
 33:{64:'t1',66:'t2',67:'t3',68:'t4',69:'t5',72:'t26',73:'t25',74:'t24',75:'t27',76:'t29',77:'t30',78:'t31',79:'t32',81:'t33',82:'t34'},
 34:{85:'t1',86:'t2',87:'t6',90:'t4',94:'t13',95:'t11',96:'t16',97:'t17',98:'t18',99:'t19',102:'t14',104:'t20',105:'t10',106:'t15',108:'t21',109:'t22',110:'t23',111:'t24',113:'t25',114:'t26',115:'t27'},
 35:{91:'t15'}}
os.makedirs(S+'nbclean',exist_ok=True)
for lab,m in VID.items():
  for k,tid in m.items():
    src=glob.glob(S+f'bt4img/i-0??-{k:03d}.png')[0]; dst=S+f'nbclean/{lab}_{k}.jpg'
    vidstill.clean(src,dst)
    subprocess.run(['python3','tools/p4addphoto.py',str(lab),tid,dst,'Name it: at the probe tip','🎥 Lab video still (your notebook)'],check=True)
for f in sorted(glob.glob(S+'h35/*.jpg')):
  k,t=os.path.basename(f)[:-4].split('_'); k=int(k)
  if k in (156,160,164,165,166,167,169,172,173,174): continue
  subprocess.run(['python3','tools/p4addphoto.py','35',t,f,'Name it: the structure shaded red','📖 Lab 35 notes (your notebook), highlight image'],check=True)
