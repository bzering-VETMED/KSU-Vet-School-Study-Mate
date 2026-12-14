# Build: Gross Anatomy I FINAL (Tue 12/15) · hub + 3 blueprint-weighted practice finals + weak-spot final + skim sheet.
# Run from repo root: python3 tools/anat_final.py   (questions in tools/anat_final_bank_*.py, skim sheet in tools/anat_final_skim.md)
import html, time, re, json, random, sys, os
sys.path.insert(0, 'tools')
from anat_final_bank_a import A
from anat_final_bank_b import B
from anat_final_bank_c import C
from anat_final_bank_weak import W
E = html.escape; V = str(int(time.time()))
_py = open('tools/sys_lecture.py').read()
CSS = re.search(r"^CSS='''(.*?)'''", _py, re.S | re.M).group(1)
JS = re.search(r"^JS='''(.*?)'''", _py, re.S | re.M).group(1)
SW = '<script>if("serviceWorker"in navigator)navigator.serviceWorker.register("sw.js",{updateViaCache:"none"}).then(r=>r.update()).catch(()=>{})</script>'
BANK = {**A, **B, **C}
# Final blueprint order + questions per exam
BP = [('Intro & terminology', 2), ('Osteology', 4), ('Arthrology', 4), ('Radiology intro & osteology', 2), ('Integument', 2),
      ('Myology', 10), ('Thorax', 6), ('Adult & fetal circulation', 2), ('Intro nervous system', 4), ('Autonomic nervous system', 6),
      ('Radiology thorax', 2), ('Thoracic limb vessels & nerves', 2), ('Abdominal cavity', 10), ('Urinary', 2), ('Male repro', 8),
      ('Female repro', 8), ('Radiology abdomen', 2), ('Pelvic limb vessels & nerves', 2), ('Digestive head', 4), ('Eye & ear', 4),
      ('Head vessels', 2), ('Respiratory head', 2), ('Meninges & brain', 4), ('Cranial nerves', 4), ('Spinal cord & ligaments', 2)]
assert sum(n for _, n in BP) == 100
for t, n in BP:
    assert len(BANK[t]) >= 3 * n, (t, len(BANK[t]))

def page(fn, title, sub, items, note):
    rows = []; sec = None; t = 0
    for i, (s, stem, opts, why) in enumerate(items, 1):
        tgt = [0, 3, 2, 1, 2, 0, 1, 3][t % 8]; t += 1
        o = opts[1:]; random.Random(sum(map(ord, stem))).shuffle(o); o.insert(tgt, opts[0])
        if s != sec:
            rows.append(f'<div class="note" style="margin-top:14px"><b>{E(s)}</b></div>'); sec = s
        ob = ''.join(f'<button class="opt">{chr(65+j)}. {E(x)}</button>' for j, x in enumerate(o))
        rows.append(f'<div class="q" data-a="{json.dumps([tgt])}" data-m="0"><h3><span>Q{i}</span>{E(stem)}</h3>{ob}<div class="why">✅ <b>{chr(65+tgt)}</b> · {E(why)}</div></div>')
    open(fn, 'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(title)}</title><style>{CSS}</style></head><body><div class="wrap"><a class="back" href="gross-anatomy-final.html?v={V}">← Back to the Final</a><div class="hero"><h1>{E(title)}</h1><p>{E(sub)}</p></div><div class="note">{note}</div><div class="bar"><button id="shuf">🎲 Shuffle</button><button id="miss">🔁 Misses only</button><button id="all">↺ Show all</button><span class="score" id="sc"></span></div><div id="qs">{"".join(rows)}</div></div><script>{JS}</script>{SW}</body></html>')

NOTE = ('Weighted exactly like the final blueprint (100 Q). Need ~86–88% (miss ≤12–14) to keep the A. '
        '<b>In the room:</b> say the answer before reading the letters · NOT = mark T/F on each · respectively = match in order · keep your first answer.')
for k in range(3):
    items = []
    for t, n in BP:
        items += [(t, *q[:1], q[1], q[2]) for q in BANK[t][k * n:(k + 1) * n]]
    page(f'gross-anatomy-final-practice{k+1}.html', f'🎯 Practice Final {k+1}', '100 Q · blueprint-weighted · tap to check', items, NOTE)
witems = [(s, stem, opts, why) for s, stem, opts, why in W]
page('gross-anatomy-final-weak.html', '🎯 Weak-Spot Final', f'{len(W)} Q · every old exam + mock miss, re-worded', witems,
     'Every miss from solo Exams 1–4, the study sessions and the mock final, asked a NEW way (often reversed). Do this one LAST, cold.')

# skim sheet: markdown-lite → HTML
md = open('tools/anat_final_skim.md').read().splitlines()
out = []; inul = False
def inline(x):
    x = E(x); return re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', x)
for ln in md:
    if ln.startswith('- '):
        if not inul: out.append('<ul>'); inul = True
        out.append(f'<li>{inline(ln[2:])}</li>'); continue
    if inul: out.append('</ul>'); inul = False
    if ln.startswith('## '): out.append(f'<h2 style="color:#5b2c7c;margin:20px 0 6px">{inline(ln[3:])}</h2>')
    elif ln.startswith('# '): continue
    elif ln.strip(): out.append(f'<p>{inline(ln)}</p>')
if inul: out.append('</ul>')
open('gross-anatomy-final-skim.html', 'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Skim Sheet</title><style>{CSS} li{{margin:4px 0;line-height:1.45}} ul{{padding-left:20px}}</style></head><body><div class="wrap"><a class="back" href="gross-anatomy-final.html?v={V}">← Back to the Final</a><div class="hero"><h1>👀 Skim Sheet</h1><p>Everything we did NOT quiz in chat · quick look-over</p></div><div class="note">{"".join(out)}</div></div>{SW}</body></html>')

# flexor/extensor stick-figure sheet
import anat_flexors; anat_flexors.build(CSS, V, SW)

# hub
hub = open('gross-anatomy-lecture.html').read()
head = hub.split('<body>')[0]
tiles = [('gross-anatomy-final-flexors.html', '🦴', 'Flexors & Extensors', 'Stick figures · every joint · every muscle'),
         ('gross-anatomy-final-practice1.html', '🎯', 'Practice Final 1', '100 Q · blueprint-weighted'),
         ('gross-anatomy-final-practice2.html', '🎯', 'Practice Final 2', '100 Q · different questions'),
         ('gross-anatomy-final-practice3.html', '🎯', 'Practice Final 3', '100 Q · different questions'),
         ('gross-anatomy-final-weak.html', '🔥', 'Weak-Spot Final', f'{len(W)} Q · every old miss, re-worded · do it last'),
         ('gross-anatomy-final-skim.html', '👀', 'Skim Sheet', 'Everything not quizzed in chat')]
T = ''.join(f'<a class="tile" href="{f}?v={V}"><div class="emoji">{e}</div><h2>{E(h)}</h2><p>{E(p)}</p></a>' for f, e, h, p in tiles)
open('gross-anatomy-final.html', 'w').write(head.replace('<title>', '<title>Final · ', 1) + f'<body><div class="wrap"><section class="hero"><h1>🏁 Gross Anatomy I · FINAL</h1><p>Tue 12/15 · 1:00 PM · 100 Q / 200 pts · cumulative</p></section><div class="nav"><a href="gross-anatomy-lecture.html?v={V}">← Back</a></div><div class="grid">{T}</div><div class="footer">KSU Vet School Study Mate · Fall 2026</div></div>{SW}</body></html>')
tile = f'<a class="tile" href="gross-anatomy-final.html?v={V}"><div class="emoji">🏁</div><h2>FINAL · Tue 12/15</h2><p>3 practice finals · weak-spot final · skim sheet</p></a>'
hub = re.sub(r'<a class="tile" href="gross-anatomy-final\.html[^"]*">.*?</a>', '', hub)
hub = hub.replace('<div class="grid">', '<div class="grid">' + tile, 1)
open('gross-anatomy-lecture.html', 'w').write(hub)
g = open('gross-anatomy.html').read()
gt = f'<a class="tile" href="gross-anatomy-final.html?v={V}"><div class="emoji">🏁</div><h2>Lecture FINAL · Tue 12/15</h2><p>3 practice finals · weak-spot final · skim sheet</p></a>'
g = re.sub(r'<a class="tile" href="gross-anatomy-final\.html[^"]*">.*?</a>\n?', '', g)
g = g.replace('<a class="tile" href="gross-anatomy-lab.html', gt + '\n<a class="tile" href="gross-anatomy-lab.html', 1)
open('gross-anatomy.html', 'w').write(g)
sw = open('sw.js').read()
sw = re.sub(r"const CACHE='ksu-study-mate-v(\d+)-\d+'", lambda m: f"const CACHE='ksu-study-mate-v{int(m.group(1))+1}-{V}'", sw)
open('sw.js', 'w').write(sw)
print('built 3 practice finals x100,', len(W), 'weak, skim, hub')
