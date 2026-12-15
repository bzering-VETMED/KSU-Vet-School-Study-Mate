# Schematic lateral-view skeletons with each muscle drawn origin → insertion. Dog faces LEFT (cranial = left). Written by Claude.
# Schematic, not traced from an atlas: landmarks sit where they are relative to each other, so the attachments and the
# side of each joint a muscle crosses are correct.
import html
E = html.escape
PINK, BLUE, ORANGE = '#e8476a', '#1e88e5', '#f57c00'
BONE = '#cfc3d6'

def path(pts):
    d = f'M{pts[0][0]},{pts[0][1]}'
    for p in pts[1:]: d += f' L{p[0]},{p[1]}'
    return d

def fig(title, bones, landmarks, muscles, note):
    svg = []
    for kind, pts in bones:
        if kind == 'poly':
            svg.append(f'<polygon points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="#efe8f3" stroke="{BONE}" stroke-width="2"/>')
        else:
            svg.append(f'<path d="{path(pts)}" stroke="{BONE}" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    for name, col, pts, _ in muscles:
        svg.append(f'<path d="{path(pts)}" stroke="{col}" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".9"/>')
        svg.append(f'<circle cx="{pts[0][0]}" cy="{pts[0][1]}" r="4.5" fill="{col}"/><path d="M{pts[-1][0]-5},{pts[-1][1]-5} l10,10 m0,-10 l-10,10" stroke="{col}" stroke-width="3"/>')
    for (x, y, lab, anc) in landmarks:
        svg.append(f'<circle cx="{x}" cy="{y}" r="2.5" fill="#5b2c7c"/><text x="{x + (6 if anc == "start" else -6)}" y="{y + 3}" text-anchor="{anc}" font-size="9" fill="#5b2c7c">{E(lab)}</text>')
    for i, (name, col, pts, _) in enumerate(muscles, 1):
        m = pts[len(pts) // 2] if len(pts) > 2 else ((pts[0][0] + pts[1][0]) / 2, (pts[0][1] + pts[1][1]) / 2)
        svg.append(f'<circle cx="{m[0]:.0f}" cy="{m[1]:.0f}" r="9" fill="#fff" stroke="{col}" stroke-width="3"/><text x="{m[0]:.0f}" y="{m[1]+4:.0f}" text-anchor="middle" font-size="11" font-weight="900" fill="{col}">{i}</text>')
    key = ''.join(f'<li style="margin:5px 0"><b style="color:{col}">{i}. {E(n)}</b><br><span style="font-size:13px">{E(info)}</span></li>' for i, (n, col, _, info) in enumerate(muscles, 1))
    return (f'<figure style="margin:0 0 14px;background:#fff;border:1px solid #eadcf0;border-radius:16px;padding:8px">'
            f'<div style="font-weight:900;color:#5b2c7c;text-align:center;font-size:17px">{E(title)}</div>'
            f'<svg viewBox="-34 0 334 405" width="100%" role="img" aria-label="{E(title)}"><text x="-30" y="12" font-size="10" fill="#786c7c">◀ CRANIAL</text><text x="296" y="12" text-anchor="end" font-size="10" fill="#786c7c">CAUDAL ▶</text>{"".join(svg)}</svg>'
            f'<div style="font-size:12px;color:#786c7c;text-align:center">● = origin · ✕ = insertion</div><ol style="list-style:none;padding-left:4px;margin:6px 0">{key}</ol>'
            f'<div class="note" style="font-size:13px;margin:4px 0 0">{note}</div></figure>')

F_BONES = [
    ('poly', [(150, 22), (222, 40), (140, 120), (124, 112)]),
    ('line', [(130, 122), (182, 215)]),
    ('line', [(170, 222), (152, 318)]),
    ('line', [(205, 200), (188, 222), (166, 318)]),
    ('line', [(150, 326), (170, 330)]), ('line', [(172, 328), (188, 322)]),
    ('line', [(158, 334), (166, 372)]),
    ('line', [(166, 374), (150, 382), (136, 388), (124, 392)]),
]
F_LAND = [(178, 30, 'scapular spine', 'start'), (122, 108, 'supraglenoid tubercle', 'end'), (118, 124, 'greater tubercle', 'end'),
          (140, 152, 'deltoid tuberosity', 'end'), (206, 198, 'olecranon', 'start'), (170, 228, 'radial tuberosity', 'end'),
          (188, 210, 'epicondyles', 'start'), (190, 322, 'accessory carpal', 'start'), (124, 392, 'P3', 'end')]
F_PROX = [
    ('Supraspinatus', BLUE, [(160, 45), (132, 92), (120, 122)], 'Supraspinous fossa → greater tubercle. CRANIAL to the shoulder → EXTENDS the shoulder (suprascapular n.).'),
    ('Deltoideus', PINK, [(178, 34), (150, 96), (141, 150)], 'Scapular spine + acromion → deltoid tuberosity. Caudolateral to the shoulder → FLEXES the shoulder only (axillary n.).'),
    ('Teres major (medial)', PINK, [(218, 44), (168, 110), (150, 152)], 'Caudal angle of the scapula → teres major tuberosity. Caudal to the shoulder → FLEXES the shoulder (axillary n.).'),
    ('Biceps brachii', ORANGE, [(122, 108), (110, 150), (138, 200), (170, 228)], 'Supraglenoid tubercle → radial + ulnar tuberosities. CRANIAL to shoulder AND elbow → EXTENDS shoulder, FLEXES elbow (musculocutaneous n.).'),
    ('Triceps, long head', ORANGE, [(205, 70), (212, 140), (206, 198)], 'Caudal border of the scapula → olecranon. CAUDAL to both → FLEXES shoulder, EXTENDS elbow (radial n.).'),
    ('Triceps, lateral head', BLUE, [(140, 132), (178, 150), (204, 196)], 'Proximal humerus → olecranon. Crosses only the elbow, caudally → EXTENDS the elbow (radial n.).'),
    ('Brachialis', PINK, [(150, 140), (160, 175), (150, 205), (168, 230)], 'Caudolateral humerus, winds to the front → radial + ulnar tuberosities. CRANIAL to the elbow → FLEXES the elbow (musculocutaneous n.).'),
]
F_DIST = [
    ('Flexor carpi ulnaris', PINK, [(190, 210), (186, 270), (189, 322)], 'MEDIAL epicondyle (+ olecranon) → accessory carpal bone. PALMAR to the carpus → FLEXES the carpus (ulnar n.).'),
    ('Deep digital flexor', PINK, [(186, 214), (176, 280), (170, 330), (172, 372), (146, 390), (126, 396)], 'Medial epicondyle (+ radius, ulna) → palmar P3. FLEXES carpus + all 3 phalanges (median + ulnar n.).'),
    ('Superficial digital flexor', PINK, [(192, 206), (182, 290), (178, 330), (176, 372), (150, 388)], 'Medial epicondyle → palmar P2 (forms the flexor manica). FLEXES carpus + digits, ends on P2 (median n.).'),
    ('Extensor carpi radialis', BLUE, [(184, 202), (160, 240), (146, 318), (156, 340)], 'LATERAL epicondyle region → dorsal metacarpals II/III. DORSAL to the carpus → EXTENDS the carpus (radial n.).'),
    ('Common digital extensor', BLUE, [(186, 206), (164, 260), (148, 322), (156, 360), (138, 382), (122, 386)], 'Lateral epicondyle → dorsal P3. DORSAL to carpus + digits → EXTENDS carpus + digits (radial n.).'),
]
P_BONES = [
    ('poly', [(30, 40), (60, 28), (110, 55), (160, 72), (158, 92), (120, 92), (92, 82), (40, 60)]),
    ('line', [(96, 78), (66, 172)]),
    ('line', [(66, 180), (128, 268)]),
    ('line', [(126, 268), (150, 252)]),
    ('line', [(128, 276), (120, 338)]),
    ('line', [(120, 340), (106, 350), (94, 356), (82, 360)]),
]
P_LAND = [(36, 44, 'tuber coxae', 'end'), (158, 90, 'ischiatic tuberosity', 'start'), (110, 70, 'greater trochanter', 'start'),
          (90, 104, 'lesser trochanter', 'end'), (56, 166, 'patella', 'end'), (58, 186, 'tibial tuberosity', 'end'),
          (82, 162, 'supracondylar tuberosity', 'start'), (152, 250, 'calcaneal tuber', 'start'), (82, 360, 'P3', 'end')]
P_PROX = [
    ('Iliopsoas', PINK, [(20, 70), (60, 80), (90, 102)], 'Lumbar vertebrae + ilium → lesser trochanter. CRANIAL to the hip → FLEXES the hip.'),
    ('Middle gluteal', BLUE, [(58, 34), (90, 50), (110, 70)], 'Gluteal surface of the ilium → greater trochanter. EXTENDS the hip (cranial gluteal n.).'),
    ('Rectus femoris', ORANGE, [(80, 74), (62, 120), (56, 166), (58, 186)], 'Ilium just cranial to the acetabulum → patella → tibial tuberosity. CRANIAL to hip + stifle → FLEXES hip, EXTENDS stifle (femoral n.).'),
    ('Vastus muscles (rest of quadriceps)', BLUE, [(100, 90), (74, 130), (58, 168), (58, 186)], 'Proximal femur → patella → tibial tuberosity. CRANIAL to the stifle only → EXTENDS the stifle (femoral n.).'),
    ('Biceps femoris', ORANGE, [(158, 88), (118, 130), (90, 170), (88, 192), (115, 228), (150, 252)], 'Ischiatic tuberosity → lateral stifle/tibia + calcaneus. CAUDAL → EXTENDS hip, FLEXES stifle, EXTENDS hock (sciatic n.).'),
    ('Semitendinosus (medial)', ORANGE, [(160, 94), (124, 140), (96, 178), (92, 202), (122, 236), (150, 254)], 'Ischiatic tuberosity → medial tibia + calcaneus. EXTENDS hip, FLEXES stifle, EXTENDS hock (sciatic n.).'),
    ('Semimembranosus (medial)', BLUE, [(156, 96), (112, 140), (84, 168)], 'Ischiatic tuberosity → medial femoral condyle/tibia. CAUDAL to the hip → EXTENDS the hip (sciatic n.).'),
]
P_DIST = [
    ('Gastrocnemius', ORANGE, [(82, 162), (104, 200), (128, 240), (150, 252)], 'Supracondylar tuberosities (caudal femur) → calcaneal tuber. CAUDAL to stifle + PLANTAR to hock → FLEXES stifle, EXTENDS hock (tibial n.).'),
    ('Superficial digital flexor', ORANGE, [(86, 166), (114, 210), (152, 254), (134, 300), (124, 340), (98, 356)], 'Lateral supracondylar tuberosity → over the calcaneus → plantar P2. EXTENDS hock, FLEXES digits (tibial n.).'),
    ('Cranial tibial', PINK, [(62, 188), (94, 236), (122, 276)], 'Proximal cranial tibia → dorsal proximal metatarsals. DORSAL to the hock → FLEXES the hock (fibular n.).'),
    ('Long digital extensor', ORANGE, [(66, 176), (98, 236), (120, 280), (112, 338), (96, 350), (80, 356)], 'Extensor fossa of the femur → dorsal P3. DORSAL to hock + digits → FLEXES hock, EXTENDS digits (fibular n.). "Expect 100%."'),
]
LEGEND = (f'<div class="note" style="font-size:13px"><b style="color:{PINK}">Pink = FLEXOR</b> · <b style="color:{BLUE}">blue = EXTENSOR</b> · '
          f'<b style="color:{ORANGE}">orange = crosses 2+ joints with different actions</b>. Dog faces left. Schematic lateral view: landmarks and the side '
          'of each joint a muscle crosses are correct; shapes are simplified. Medial muscles are drawn on the same picture and marked "(medial)".</div>')

def block():
    return ('<h2>Muscle maps: origin → insertion</h2>' + LEGEND +
            '<h2 style="font-size:18px">Thoracic limb</h2>' +
            fig('Shoulder + elbow muscles', F_BONES, F_LAND, F_PROX, '<b>Shoulder bends BACK</b> (deltoideus, teres major, triceps long head behind it) · <b>elbow bends FRONT</b> (biceps, brachialis in front).') +
            fig('Carpus + digit muscles', F_BONES, F_LAND, F_DIST, '<b>Medial epicondyle = flexors (palmar)</b> · <b>lateral epicondyle = extensors (dorsal)</b> · radial n. = every extensor.') +
            '<h2 style="font-size:18px">Pelvic limb</h2>' +
            fig('Hip + stifle muscles', P_BONES, P_LAND, P_PROX, '<b>Hip flips FORWARD</b> (iliopsoas, rectus femoris in front) · <b>stifle bends BACK</b> (hamstrings behind, quadriceps in front).') +
            fig('Hock + digit muscles', P_BONES, P_LAND, P_DIST, 'Front of crus = <b>fibular n.</b> (flex hock, extend digits) · back of crus = <b>tibial n.</b> (extend hock, flex digits). Everything on the calcaneus EXTENDS the hock.'))
