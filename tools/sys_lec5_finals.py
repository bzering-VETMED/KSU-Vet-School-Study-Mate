# Build: 5 practice FINALS for the Systems Final (endocrine 2/3 + review 1/3, like the real 97-Q exam), tap-to-check.
# Pools = tools/sys_lec5_practice.py Q list + tools/sys_lec5_bank2.py B2. Run BEFORE tools/sys_lec5_terms.py.
import html,time,re,json,random
E=html.escape; V=str(int(time.time()))
_py=open('tools/sys_lecture.py').read()
CSS=re.search(r"^CSS='''(.*?)'''",_py,re.S|re.M).group(1)
JS=re.search(r"^JS='''(.*?)'''",_py,re.S|re.M).group(1)
SW='<script>if("serviceWorker"in navigator)navigator.serviceWorker.register("sw.js",{updateViaCache:"none"}).then(r=>r.update()).catch(()=>{})</script>'
src=open('tools/sys_lec5_practice.py').read(); ns={'SA':' (select ALL that apply)'}
exec(src[src.index('Q=['):src.index('\n]\n')+3],ns); Q1=ns['Q']
ns2={}; exec(open('tools/sys_lec5_bank2.py').read(),ns2); B2=ns2['B2']
ALL=Q1+B2
endo=[q for q in ALL if q[0].startswith('LC')]
cases={}
for q in ALL:
    if q[0].startswith('Case'): cases.setdefault(q[0],[]).append(q)
caselist=list(cases.values())
rev={k:[q for q in ALL if q[0]==f'Review · {k}'] for k in ['Basel','Hall','Musch','Poole']}
NEX=5; PLAN={'endo':18,'Basel':7,'Hall':2,'Musch':2,'Poole':1}
def deal(pool,n,seed):
    pool=pool[:]; random.Random(seed).shuffle(pool); out=[]
    for i in range(NEX): out.append([pool[(i*n+j)%len(pool)] for j in range(n)])
    return out
dE=deal(endo,PLAN['endo'],11); dR={k:deal(rev[k],PLAN[k],20+i) for i,k in enumerate(['Basel','Hall','Musch','Poole'])}
def balance(Q,seed):
    Q=[list(q) for q in Q]; t=seed
    for q in Q:
        s,stem,opts,ans,why=q
        if len(ans)==1:
            tgt=[0,3,2,1][t%4]%len(opts); t+=1; o=opts[:]; c=ans[0]; o[c],o[tgt]=o[tgt],o[c]; q[2]=o; q[3]=[tgt]
        else:
            idx=list(range(len(opts))); random.Random(hash(stem)%9973).shuffle(idx); q[2]=[opts[j] for j in idx]; q[3]=sorted(idx.index(a) for a in ans)
    return Q
for n in range(NEX):
    std=sorted(dE[n],key=lambda q:q[0]); cs=caselist[n%len(caselist)]
    rv=dR['Basel'][n]+dR['Hall'][n]+dR['Musch'][n]+dR['Poole'][n]
    Q=balance(std+cs+rv,n)
    rows=[];sec=None
    for i,(s,stem,opts,ans,why) in enumerate(Q,1):
        if s!=sec: rows.append(f'<div class="note" style="margin-top:14px"><b>{E(s)}</b></div>');sec=s
        m=len(ans)>1
        ob=''.join(f'<button class="opt">{chr(65+j)}. {E(o)}</button>' for j,o in enumerate(opts))
        rows.append(f'<div class="q" data-a="{json.dumps(ans)}" data-m="{int(m)}"><h3><span>Q{i}</span>{E(stem)}</h3>{ob}{"<button class=chk>Check ✓</button>" if m else ""}<div class="why">✅ <b>{", ".join(chr(65+a) for a in ans)}</b> · {E(why)}</div></div>')
    note=f'Practice Final {n+1}: same mix as the real final (about 2/3 endocrine incl. one 3-question case, 1/3 review: Basel, Hall, Musch, Poole). Claude-written from the lecture slides and transcripts, not old exams. Select-alls: mark every letter T/F, then ✓ Check.'
    fn=f'systems-lec5-final{n+1}.html'
    open(fn,'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Practice Final {n+1}</title><style>{CSS}</style></head><body><div class="wrap"><a class="back" href="systems-lec-exam5.html?v={V}">← Back to the Final</a><div class="hero"><h1>📝 Practice Final {n+1}</h1><p>{len(Q)} Q · endocrine + case + review</p></div><div class="note">{note}</div><div class="bar"><button id="shuf">🎲 Shuffle</button><button id="miss">🔁 Misses only</button><button id="all">↺ Show all</button><span class="score" id="sc"></span></div><div id="qs">{"".join(rows)}</div></div><script>{JS}</script>{SW}</body></html>')
    print(fn,len(Q),'case:',cs[0][0])
print('pools endo',len(endo),'cases',len(caselist),{k:len(v) for k,v in rev.items()})
