# Build gross-anatomy-final-flexors.html: stick-figure flexor/extensor surfaces + muscles per joint. Written by Claude.
# Called from tools/anat_final.py (needs CSS, V, SW passed in).
import math, html
E = html.escape

def limb_svg(title, pts, names, sides):
    """pts: list of (x,y) along the limb, proximal first. names: joint labels for pts[1:-1]. sides: flexor-surface word per joint."""
    W, H = 300, 330
    seg = ''.join(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="#3b2a4a" stroke-width="7" stroke-linecap="round"/>' for a, b in zip(pts, pts[1:]))
    marks = ''
    for i in range(1, len(pts) - 1):
        A, J, B = pts[i - 1], pts[i], pts[i + 1]
        u = (A[0] - J[0], A[1] - J[1]); v = (B[0] - J[0], B[1] - J[1])
        nu = math.hypot(*u); nv = math.hypot(*v)
        bx, by = u[0] / nu + v[0] / nv, u[1] / nu + v[1] / nv; nb = math.hypot(bx, by) or 1; bx, by = bx / nb, by / nb
        r = 26
        p1 = (J[0] + u[0] / nu * r, J[1] + u[1] / nu * r); p2 = (J[0] + v[0] / nv * r, J[1] + v[1] / nv * r)
        cross = u[0] * v[1] - u[1] * v[0]; sweep = 1 if cross > 0 else 0
        marks += f'<path d="M{J[0]},{J[1]} L{p1[0]:.1f},{p1[1]:.1f} A{r},{r} 0 0 {sweep} {p2[0]:.1f},{p2[1]:.1f} Z" fill="#e8476a" opacity=".55"/>'
        lx, ly = J[0] + bx * 50, J[1] + by * 50
        ex, ey = J[0] - bx * 44, J[1] - by * 44
        anchor = 'end' if bx < -0.2 else ('start' if bx > 0.2 else 'middle')
        eanchor = 'end' if -bx < -0.2 else ('start' if -bx > 0.2 else 'middle')
        marks += f'<circle cx="{J[0]}" cy="{J[1]}" r="7" fill="#fff" stroke="#3b2a4a" stroke-width="3"/>'
        marks += f'<text x="{lx:.0f}" y="{ly:.0f}" text-anchor="{anchor}" font-size="13" font-weight="800" fill="#c2185b">{E(names[i-1])}</text>'
        marks += f'<text x="{lx:.0f}" y="{ly+15:.0f}" text-anchor="{anchor}" font-size="11" fill="#c2185b">flexes {E(sides[i-1])}</text>'
        marks += f'<text x="{ex:.0f}" y="{ey+4:.0f}" text-anchor="{eanchor}" font-size="10" fill="#1565c0">extensor side</text>'
    return (f'<figure style="margin:0;background:#fff;border:1px solid #eadcf0;border-radius:16px;padding:8px">'
            f'<svg viewBox="-40 0 {W+40} {H}" width="100%" role="img" aria-label="{E(title)}">'
            f'<text x="-30" y="16" font-size="12" fill="#786c7c">◀ CRANIAL (head)</text><text x="{W-5}" y="16" text-anchor="end" font-size="12" fill="#786c7c">CAUDAL ▶</text>'
            f'{seg}{marks}</svg><figcaption style="text-align:center;font-weight:800;color:#5b2c7c">{E(title)}</figcaption></figure>')

FORE = limb_svg('Thoracic limb (dog facing left)',
                [(175, 30), (120, 95), (175, 160), (150, 245), (170, 305)],
                ['Shoulder', 'Elbow', 'Carpus'], ['CAUDALLY', 'CRANIALLY', 'PALMAR'])
HIND = limb_svg('Pelvic limb (dog facing left)',
                [(70, 45), (130, 80), (95, 160), (165, 235), (145, 305)],
                ['Hip', 'Stifle', 'Hock'], ['CRANIALLY', 'CAUDALLY', 'DORSALLY'])

TABLE_FORE = [
    ('Shoulder', 'CAUDAL', 'Deltoideus, teres major (axillary n.) · triceps LONG head (radial n.)', 'Supraspinatus (suprascapular n.) · biceps brachii (musculocutaneous n.) · brachiocephalicus'),
    ('Elbow', 'CRANIAL ★ the exception', 'Biceps brachii + brachialis (musculocutaneous n.)', 'Triceps brachii + anconeus (radial n.)'),
    ('Carpus', 'PALMAR', 'Flexor carpi radialis + flexor carpi ulnaris — MEDIAL epicondyle (median + ulnar n.)', 'Extensor carpi radialis — LATERAL epicondyle (radial n.)'),
    ('Digits', 'PALMAR', 'Superficial digital flexor (ends P2) + deep digital flexor (P3) (median + ulnar n.)', 'Common + lateral digital extensors (radial n.)'),
]
TABLE_HIND = [
    ('Hip', 'CRANIAL', 'Iliopsoas · tensor fasciae latae · rectus femoris · sartorius', 'Hamstrings: biceps femoris, semitendinosus, semimembranosus (sciatic n.) · middle gluteal (cranial gluteal n.)'),
    ('Stifle', 'CAUDAL', 'Biceps femoris · semitendinosus · gastrocnemius', 'Quadriceps femoris (femoral n.) · tensor fasciae latae'),
    ('Hock (tarsus)', 'DORSAL (cranial)', 'Cranial tibial · long digital extensor (fibular n.)', 'Gastrocnemius + superficial digital flexor (tibial n.) via the common calcanean tendon'),
    ('Digits', 'PLANTAR', 'Superficial + deep digital flexors (tibial n.)', 'Long + lateral digital extensors (fibular n.)'),
]
TWO = [
    ('Biceps brachii', 'cranial shoulder + cranial elbow', 'EXTENDS shoulder · FLEXES elbow'),
    ('Triceps (long head)', 'caudal shoulder + caudal elbow', 'FLEXES shoulder · EXTENDS elbow'),
    ('Deltoideus', 'caudal shoulder only', 'FLEXES shoulder (nothing else)'),
    ('Supraspinatus', 'cranial shoulder only', 'EXTENDS shoulder · NO flexor action anywhere'),
    ('Rectus femoris', 'cranial hip + cranial stifle', 'FLEXES hip · EXTENDS stifle'),
    ('Biceps femoris', 'caudal hip + caudal stifle + hock (calcanean tendon)', 'EXTENDS hip · FLEXES stifle · EXTENDS hock'),
    ('Gastrocnemius', 'caudal stifle + caudal/plantar hock', 'FLEXES stifle · EXTENDS hock'),
    ('Long digital extensor ★', 'dorsal hock + dorsal digits', 'FLEXES hock · EXTENDS digits ("expect 100%")'),
]

def table(rows):
    h = '<tr><th style="width:17%">Joint</th><th style="width:17%">Flexor side</th><th style="color:#c2185b">FLEXORS</th><th style="color:#1565c0">EXTENSORS</th></tr>'
    return '<table>' + h + ''.join(f'<tr><td><b>{E(a)}</b></td><td><b>{E(b)}</b></td><td>{E(c)}</td><td>{E(d)}</td></tr>' for a, b, c, d in rows) + '</table>'

import anat_muscle_maps

def build(CSS, V, SW):
    two = '<table><tr><th>Muscle</th><th>Crosses</th><th>Action</th></tr>' + ''.join(f'<tr><td><b>{E(a)}</b></td><td>{E(b)}</td><td>{E(c)}</td></tr>' for a, b, c in TWO) + '</table>'
    tcss = 'table{width:100%;table-layout:fixed;hyphens:auto;-webkit-hyphens:auto;border-collapse:collapse;background:#fff;border-radius:14px;overflow:hidden;font-size:13px;margin:8px 0 14px}th,td{border:1px solid #eadcf0;padding:5px;text-align:left;vertical-align:top}th{background:#f6eefa;color:#5b2c7c}.figs{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:10px 0}@media(max-width:720px){.figs{grid-template-columns:1fr}}h2{color:#5b2c7c;margin:18px 0 6px}'
    body = f'''<div class="note"><b>The one rule:</b> a muscle on the <b style="color:#c2185b">flexor side</b> of a joint FLEXES it; on the other side it EXTENDS it. Do each joint the muscle crosses separately.</div>
<div class="note"><b>Hooks:</b> 🦴 <b>Shoulder bends BACK, Elbow bends FRONT</b> (elbow = the exception) · 🐾 Carpus + digits bend back (palmar; digits not drawn)<br>🦵 <b>Hip and Hock flip FORWARD</b>, Stifle bends back · digits bend back (plantar)<br>➡️ The flexor sides <b>zig-zag</b> down each limb.</div>
<div class="figs">{FORE}{HIND}</div>
<div class="note" style="font-size:13px">🔴 Pink wedge = inside of the angle = <b>flexor surface</b> (closing it = flexion). 🔵 Opposite side = extensor surface.</div>
{anat_muscle_maps.block()}
<h2>Thoracic limb</h2>{table(TABLE_FORE)}
<div class="note">Shortcut: <b>radial nerve = ALL the extensors</b> of elbow, carpus and digits. <b>Medial epicondyle = flexors, lateral epicondyle = extensors.</b></div>
<h2>Pelvic limb</h2>{table(TABLE_HIND)}
<div class="note">Shortcut: <b>cranial crus = fibular n. (flex hock, extend digits)</b> · <b>caudal crus = tibial n. (extend hock, flex digits)</b> · hamstrings = sciatic n. · quadriceps = femoral n.</div>
<h2>Two-joint muscles (exam favorites)</h2>{two}
<div class="note"><b>3-step method in the room:</b> 1) Where does it attach? 2) Which joints does it cross? 3) Which side of EACH joint? → flexor side = flexes, other side = extends.</div>'''
    open('gross-anatomy-final-flexors.html', 'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Flexor & Extensor Cheat Sheet</title><style>{CSS}{tcss}</style></head><body><div class="wrap"><a class="back" href="gross-anatomy-final.html?v={V}">← Back to the Final</a><div class="hero"><h1>🦴 Flexors & Extensors</h1><p>Stick figures · every joint · every muscle group</p></div>{body}</div>{SW}</body></html>')
