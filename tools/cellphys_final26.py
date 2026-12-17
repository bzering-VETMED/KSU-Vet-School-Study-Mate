# Cell Physiology FINAL (Thu 12/17/2026 1:00 PM) · LC34-LC43 (67.5 pts) + comprehensive (32 pts)
# Pages: Schultz 2024 + 2025 finals answered (tap-to-reveal, with the exam figures), a repeated-topics page, 2 NEW practice finals,
# and one review-only (comprehensive LC01-33) practice exam. Called by tools/cellphys.py -> build_final26(HUB, V) returns hub tiles.
import html, json, os, re, random
import deck
from cellphys_pathways import _copyjs
from cellphys_oldexams import XCSS
from cellphys_exam4 import _quiz_assets, _page, _load as _load_e4
from cellphys_final26_pf import PF1, PF2, LC1_13
E = html.escape
HERE = os.path.dirname(__file__)
PILL = {'in': ('in', 'Final lecture (LC34-43)'), 'rep': ('multi', 'asked both years')}
OLD = [('cellphys-final26-old2025.html', 'Schultz 2025 FINAL', '2025', 'Dec 15, 2025 · Lectures 33-40'),
       ('cellphys-final26-old2024.html', 'Schultz 2024 FINAL', '2024', 'Dec 9, 2024 · Lectures 33-41')]
REP = 'cellphys-final26-repeats.html'
EXTRA = '.stg .an{font-size:16px}.exq img{max-height:55vh}.exq .meta .pill{margin-left:4px}'

def card(q):
    opts = ''.join(f'<li><b>{E(l.upper())}.</b>{E(t)}</li>' for l, t in q['opts'])
    imgs = ''.join(f'<img src="assets/cellphys_final_{E(i)}.jpg" loading="lazy" alt="exam figure">' for i in q.get('img', []))
    ctx = f'<div class="ctx">{E(q["ctx"])}</div>' if q.get('ctx') else ''
    a = q['a']
    pills = ('<span class="pill multi">asked on both finals</span>' if q.get('rep') else '<span class="pill in">Final lecture (LC34-43)</span>') + ('<span class="pill multi">select all</span>' if q.get('multi') else '')
    meta = f'<span class="meta">Schultz {E(q["year"])} final · Q{q["n"]}{pills}</span>'
    txt = {l: t for l, t in q['opts']}
    ans = '<br>'.join(f'<b>{l.upper()}.</b> {E(txt.get(l, ""))}' for l in a.get('ans', []))
    conf = a.get('conf', '')
    ans += '<span class="pill unsure">double-check</span>' if conf == 'unsure' else ('<span class="pill unsure">likely</span>' if conf == 'likely' else '')
    S = deck.stg('⬇️ Answer?', ans, False)
    fl = f'<div class="flag">⚠️ {E(a["flag"])}</div>' if a.get('flag') else ''
    S += deck.stg('💡 Why + source', f'{E(a.get("why", ""))}<div class="clue">📖 {E(a.get("cite", ""))}</div>{fl}')
    return (f'<section class="card"><div class="q exq">{meta}{ctx}{E(q["stem"])}{imgs}<ol>{opts}</ol></div>{S}'
            f'<div class="rev">💗 TAP TO REVEAL</div></section>')

def _write(fn, title, sub, sel, HUB, cj):
    cs = [card(q) for q in sel]; cs[0] = cs[0].replace('class="card"', 'class="card on"', 1)
    out = deck.page(title, sub, ''.join(cs), back=HUB)
    out = re.sub(r'← Back to [^<]+', '← Back to Cell Physiology', out, count=1).replace('</style>', XCSS + EXTRA + '</style>', 1).replace('</body>', cj + '</body>')
    open(fn, 'w').write(out)

def _norm(it):
    if isinstance(it, dict):
        return it['stem'], it['ok'], list(it['bad']), it['why'], it['cite'], it.get('sure', True)
    stem, ok, bad, why, cite, sure = it
    return stem, ok, list(bad), why, cite, sure

def quiz_page(fn, title, hero, items, seed, qcss, qjs, HUB, V, note):
    rnd = random.Random(seed); out = []; q = 0; slots = []
    for it in items:
        if isinstance(it, tuple) and it[0] == '§':
            out.append(f'<div class="sec">{E(it[1])}</div>'); continue
        stem, ok, bad, why, cite, sure = _norm(it)
        oks = ok if isinstance(ok, list) else [ok]
        if len(oks) == 1:
            if not slots:
                slots = list(range(len(bad) + 1)); rnd.shuffle(slots)
            opts = list(bad); rnd.shuffle(opts); opts.insert(min(slots.pop(), len(opts)), oks[0])
        else:
            opts = oks + bad; rnd.shuffle(opts)
        ans = sorted(opts.index(o) for o in oks); q += 1
        m = len(oks) > 1 or 'select all' in stem.lower()
        ob = ''.join(f'<button class="opt">{chr(65 + j)}. {E(o)}</button>' for j, o in enumerate(opts))
        fl = '' if sure else '<div class="flag">⚠️ Not 100% sure. Confirm against the slide/transcript.</div>'
        key = ', '.join(chr(65 + a) for a in ans)
        out.append(f'<div class="q" data-a="{json.dumps(ans)}" data-m="{int(m)}"><h3><span>Q{q}</span>{E(stem)}</h3>{ob}'
                   f'{"<button class=chk>Check ✓</button>" if m else ""}<div class="why">✅ <b>{key}</b> · {E(why)}<span class="cite">📖 {E(cite)}</span>{fl}</div></div>')
    body = (f'<div class="hero"><h1>{E(title)}</h1><p>{q} questions · {E(hero)}</p></div><div class="note">{note}</div>'
            f'<div class="bar"><button id="shuf">🎲 Shuffle</button><button id="miss">🔁 Misses only</button><button id="all">↺ Show all</button><button class="cpy" id="cpy">📋 Copy misses</button><span class="score" id="sc"></span></div>'
            f'<div id="qs">{"".join(out)}</div><div class="done-bar"><button class="cpy opt" style="width:auto;display:inline-block">📋 Copy misses</button></div>')
    open(fn, 'w').write(_page(title, qcss, body, qjs, HUB, V))
    return q

def _review_items():
    from cellphys_exams import EXAMS
    from cellphys_final import S
    rnd = random.Random(2026)
    items = [('§', 'Part 1 · LC01-LC13 (new wording; confirm against slides where flagged)')] + list(LC1_13)
    items.append(('§', 'Part 2 · LC14-LC24 · Basel metabolism + Schultz signaling intro'))
    pool = []
    for _, _, its in EXAMS:
        pool += [x for x in its if x[0] != '§']
    for x in rnd.sample(pool, 16): items.append(x)
    for sec, stem, opts, ans, why in rnd.sample(S, 14):
        o = list(opts); ok = [o[ord(c) - 97] for c in ans]; bad = [x for i, x in enumerate(o) if chr(97 + i) not in ans]
        items.append((stem, ok if len(ok) > 1 else ok[0], bad, why, f'{sec} slides/transcript/old exams', 1))
    items.append(('§', 'Part 3 · LC25-LC33 · Cell signaling, cell cycle, death, oxygen'))
    for L in _load_e4():
        for it in rnd.sample(L['quiz'], 3): items.append(it)
    return items

def build_final26(HUB, V):
    cj = _copyjs(); qcss, qjs = _quiz_assets()
    old = json.load(open(os.path.join(HERE, 'cellphys_final26_old.json')))
    head = lambda t: f'<div style="grid-column:1/-1;font-weight:900;color:#d94f7f;margin-top:8px">{t}</div>'
    tiles = head('🏁 FINAL EXAM · Thu 12/17 · 1:00-3:00 PM · Trotter 301 · LC34-LC43 (67.5 pts) + comprehensive LC01-33 (32 pts)')
    rep = [q for q in old if q.get('rep')]
    _write(REP, '🔁 Schultz FINAL repeated topics', f'{len(rep)} questions on topics asked on BOTH the 2024 and 2025 finals · highest-yield · answer out loud, then tap', rep, HUB, cj)
    tiles += f'<a class="tile" href="{REP}?v={V}" style="border:3px solid #d94f7f"><div class="emoji">🔁</div><h2>Repeated topics</h2><p>{len(rep)} questions asked on both finals · start here</p></a>'
    for fn, title, yr, sub in OLD:
        sel = [q for q in old if q['year'] == yr]
        _write(fn, '📡 ' + title, f'{sub} · {len(sel)} questions · figures included · answer out loud, then tap', sel, HUB, cj)
        tiles += f'<a class="tile" href="{fn}?v={V}"><div class="emoji">📡</div><h2>{E(title)}</h2><p>{len(sel)} questions · answered from slides/transcripts · figures</p></a>'
    note = ('Written in the style of Schultz’s old finals (single-answer and select-all, GHK / conduction-time / pathway questions). Answers come from your LC34-LC41 slides and transcripts '
            '(<b>not an official key</b>). Tap an answer; select-all needs ✓ Check. Keep your FIRST answer unless you can name the fact that proves it wrong. 📖 = slide or transcript.')
    n1 = quiz_page('cellphys-final26-practice1.html', '🧪 Practice Final 1 · neuro', 'LC34-LC41 · new questions', PF1, 11, qcss, qjs, HUB, V, note)
    n2 = quiz_page('cellphys-final26-practice2.html', '🧪 Practice Final 2 · neuro', 'LC34-LC41 · calculations, NOT-questions, scenarios', PF2, 12, qcss, qjs, HUB, V, note)
    tiles += f'<a class="tile" href="cellphys-final26-practice1.html?v={V}"><div class="emoji">🧪</div><h2>Practice Final 1 · neuro</h2><p>{n1} new questions · LC34-41</p></a>'
    tiles += f'<a class="tile" href="cellphys-final26-practice2.html?v={V}"><div class="emoji">🧪</div><h2>Practice Final 2 · neuro</h2><p>{n2} new questions · LC34-41</p></a>'
    rev = _review_items()
    note2 = ('Review-only practice for the comprehensive part (LC01-LC33). LC14-LC33 questions are reused from your verified Exam 3 / Exam 4 banks; '
             'the LC01-LC13 questions are new and flagged ⚠️ where I could not pin them to a slide. <b>Not an official key.</b>')
    n3 = quiz_page('cellphys-final26-review.html', '🧪 Review-only practice exam · LC01-LC33', 'comprehensive · Basel + Schultz', rev, 13, qcss, qjs, HUB, V, note2)
    tiles += f'<a class="tile" href="cellphys-final26-review.html?v={V}" style="border:3px solid #d94f7f"><div class="emoji">♻️</div><h2>Review-only practice exam</h2><p>{n3} questions · comprehensive LC01-LC33 · no new material</p></a>'
    print('final26', len(old), 'old Qs;', len(rep), 'repeats; practice', n1, n2, 'review', n3)
    return tiles
