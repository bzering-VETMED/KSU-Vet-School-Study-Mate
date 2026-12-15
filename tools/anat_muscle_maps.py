# Build per-joint muscle-position diagrams (flexors pink, extensors blue). Written by Claude.
import math, html
E = html.escape
FORE = [(175, 30), (120, 95), (175, 160), (150, 245), (170, 305)]   # scapula top, shoulder, elbow, carpus, paw
HIND = [(70, 45), (130, 80), (95, 160), (165, 235), (145, 305)]     # pelvis, hip, stifle, hock, paw
PINK, BLUE = '#e8476a', '#1e88e5'

def unit(x, y):
    n = math.hypot(x, y) or 1; return x / n, y / n

def bis(P, i):
    A, J, B = P[i - 1], P[i], P[i + 1]
    u = unit(A[0] - J[0], A[1] - J[1]); v = unit(B[0] - J[0], B[1] - J[1])
    return unit(u[0] + v[0], u[1] + v[1])

def diagram(P, j, title, joint_names, flex, ext, side_word):
    b = bis(P, j); J = P[j]
    bones = ''.join(f'<line x1="{a[0]}" y1="{a[1]}" x2="{c[0]}" y2="{c[1]}" stroke="#3b2a4a" stroke-width="7" stroke-linecap="round"/>' for a, c in zip(P, P[1:]))
    joints = ''.join(f'<circle cx="{p[0]}" cy="{p[1]}" r="{9 if k == j else 6}" fill="{"#ffd54f" if k == j else "#fff"}" stroke="#3b2a4a" stroke-width="3"/>' for k, p in enumerate(P[1:-1], 1))
    names = ''.join(f'<text x="{P[k][0] + (14 if k != j else 16)}" y="{P[k][1] - 10}" font-size="10" fill="#786c7c">{E(n)}</text>' for k, n in enumerate(joint_names, 1) if k != j)
    m = ''
    def band(names_, sign, color):
        out = ''
        A, B = P[j - 1], P[j + 1]
        for idx, nm in enumerate(names_):
            off = sign * (12 + idx * 9)
            s = ((A[0] * .6 + J[0] * .4) + b[0] * off * .5, (A[1] * .6 + J[1] * .4) + b[1] * off * .5)
            e = ((B[0] * .6 + J[0] * .4) + b[0] * off * .5, (B[1] * .6 + J[1] * .4) + b[1] * off * .5)
            c = (J[0] + b[0] * off * 1.3, J[1] + b[1] * off * 1.3)
            out += f'<path d="M{s[0]:.0f},{s[1]:.0f} Q{c[0]:.0f},{c[1]:.0f} {e[0]:.0f},{e[1]:.0f}" stroke="{color}" stroke-width="7" fill="none" stroke-linecap="round" opacity=".75"/>'
        tx = J[0] + b[0] * sign * (40 + 9 * len(names_)); ty = J[1] + b[1] * sign * (40 + 9 * len(names_)) + 4
        out += f'<text x="{tx:.0f}" y="{ty:.0f}" text-anchor="middle" font-size="13" font-weight="900" fill="{color}">{"FLEX" if color == PINK else "EXT"}</text>'
        return out
    m += band(flex, 1, PINK) + band(ext, -1, BLUE)
    return (f'<figure style="margin:0 0 12px;background:#fff;border:1px solid #eadcf0;border-radius:16px;padding:8px">'
            f'<div style="font-weight:900;color:#5b2c7c;text-align:center;font-size:17px">{E(title)}</div>'
            f'<div style="text-align:center;font-size:13px;color:#c2185b;font-weight:700">flexor side = {E(side_word)}</div>'
            f'<svg viewBox="-20 20 320 300" width="100%" role="img" aria-label="{E(title)}">'
            f'<text x="-15" y="34" font-size="11" fill="#786c7c">◀ CRANIAL</text><text x="295" y="34" text-anchor="end" font-size="11" fill="#786c7c">CAUDAL ▶</text>'
            f'{bones}{m}{joints}{names}</svg>'
            f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;font-size:14px"><div style="color:#c2185b"><b>FLEXORS</b><br>{"<br>".join(E(x) for x in flex)}</div><div style="color:#1565c0"><b>EXTENSORS</b><br>{"<br>".join(E(x) for x in ext)}</div></div></figure>')

FN = ['Shoulder', 'Elbow', 'Carpus']; HN = ['Hip', 'Stifle', 'Hock']
MAPS = [
    diagram(FORE, 1, 'SHOULDER', FN, ['Deltoideus', 'Teres major', 'Triceps long head'], ['Supraspinatus', 'Biceps brachii', 'Brachiocephalicus'], 'CAUDAL'),
    diagram(FORE, 2, 'ELBOW ★ the exception', FN, ['Biceps brachii', 'Brachialis'], ['Triceps brachii', 'Anconeus'], 'CRANIAL'),
    diagram(FORE, 3, 'CARPUS (+ digits)', FN, ['Flexor carpi radialis', 'Flexor carpi ulnaris', 'Superficial + deep digital flexors'], ['Extensor carpi radialis', 'Common + lateral digital extensors'], 'PALMAR'),
    diagram(HIND, 1, 'HIP', HN, ['Iliopsoas', 'Tensor fasciae latae', 'Rectus femoris', 'Sartorius'], ['Biceps femoris', 'Semitendinosus', 'Semimembranosus', 'Middle gluteal'], 'CRANIAL'),
    diagram(HIND, 2, 'STIFLE', HN, ['Biceps femoris', 'Semitendinosus', 'Gastrocnemius'], ['Quadriceps femoris', 'Tensor fasciae latae'], 'CAUDAL'),
    diagram(HIND, 3, 'HOCK (+ digits)', HN, ['Cranial tibial', 'Long digital extensor'], ['Gastrocnemius', 'Superficial digital flexor', '(common calcanean tendon)'], 'DORSAL'),
]
NERVES = ('<div class="note"><b>Nerves:</b> shoulder flexors = axillary (deltoideus, teres major) · shoulder extensor supraspinatus = suprascapular · '
          'elbow flexors = musculocutaneous · <b>all elbow/carpus/digit extensors = radial</b> · carpal/digital flexors = median + ulnar (medial epicondyle) · '
          'hip extensors = sciatic (hamstrings) + cranial gluteal · stifle extensor = femoral · <b>front of crus = fibular</b> (flex hock, extend digits) · <b>back of crus = tibial</b> (extend hock, flex digits).</div>')

def block():
    return ('<h2>Where the muscles sit</h2><div class="note" style="font-size:13px">🟡 = the joint · <b style="color:#e8476a">pink bands = flexors</b> (inside the angle) · '
            '<b style="color:#1e88e5">blue bands = extensors</b> (outside). Dog facing left. Diagrams are schematic: they show which SIDE each muscle crosses, not exact anatomy.</div>'
            '<h2 style="font-size:18px">Thoracic limb</h2>' + ''.join(MAPS[:3]) + '<h2 style="font-size:18px">Pelvic limb</h2>' + ''.join(MAPS[3:]) + NERVES)
