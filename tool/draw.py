import math, pathlib, re, sys
root = pathlib.Path(sys.argv[1]) / 'assets/nnipa'

def svg(path, wd, ht, *body):
    p = root / f'{path}.svg'
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{wd}" height="{ht}" viewBox="0 0 {wd} {ht}">\n'
                 + '\n'.join(body) + '\n</svg>\n', encoding='utf-8', newline='\n')

SKIN, INK = '#FFFFFF', '#000000'
GOLD, GREEN, RED, NIGHT, CREAM = '#F2B21B', '#0B7A46', '#C8242B', '#1D1B2E', '#F4EBD7'
R = 'stroke-linecap="round" stroke-linejoin="round"'
L = f'stroke="{INK}" stroke-width="10" {R}'
n = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def path(d, fill='none', stroke=L): return f'<path d="{d}" fill="{fill}" {stroke}/>'
def line(d, c=INK, w=10, o=None):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" {R}' + (f' stroke-opacity="{o}"' if o else '') + '/>'
def rect(x, y, w, h, c): return f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" fill="{c}"/>'
def circ(x, y, r, c, extra=''): return f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" fill="{c}" {extra}/>'
def bounds(d):
    """The box round a path's control points (absolute commands only)."""
    v, x, y, pts = re.findall(r'[A-Z]|-?[\d.]+', d), 0, 0, []
    cmd, k = '', 0
    while k < len(v):
        if v[k].isalpha(): cmd = v[k]; k += 1; continue
        if cmd == 'H': x = float(v[k]); k += 1
        elif cmd == 'V': y = float(v[k]); k += 1
        else: x, y = float(v[k]), float(v[k + 1]); k += 2
        pts.append((x, y))
    return [min(q[0] for q in pts), min(q[1] for q in pts), max(q[0] for q in pts), max(q[1] for q in pts)]
def cull(d, inner, tf):
    """Drop shapes that fall wholly outside the clip path."""
    bx = bounds(d)
    g, cx, cy = map(float, re.findall(r'-?[\d.]+', tf)) if tf else (0, 0, 0)
    c, s = math.cos(math.radians(g)), math.sin(math.radians(g))
    def keep(m):
        X, Y, W, H = map(float, m.group(1, 2, 3, 4))
        p = [(cx + (u - cx) * c - (w - cy) * s, cy + (u - cx) * s + (w - cy) * c) for u in (X, X + W) for w in (Y, Y + H)]
        out = (max(q[0] for q in p) < bx[0] or min(q[0] for q in p) > bx[2] or max(q[1] for q in p) < bx[1] or min(q[1] for q in p) > bx[3])
        return '' if out else m.group(0)
    if not tf:
        # Print motifs: judged by one point, with room for the rest of them.
        near = lambda m: m.group(0) if bx[0] - 90 < float(m[1]) < bx[2] + 90 and bx[1] - 90 < float(m[2]) < bx[3] + 90 else ''
        inner = re.sub(r'<circle cx="([^"]+)" cy="([^"]+)"[^>]*/>', near, inner)
        inner = re.sub(r'<path d="M(-?[\d.]+) (-?[\d.]+)[^>]*/>', near, inner)
    return re.sub(r'<rect x="([^"]+)" y="([^"]+)" width="([^"]+)" height="([^"]+)"[^>]*/>', keep, inner)
def clip(i, d, inner, tf=''):
    inner = cull(d, inner, tf)
    g = f'<g transform="{tf}">{inner}</g>' if tf else inner
    return f'<defs><clipPath id="{i}"><path d="{d}"/></clipPath></defs>\n<g clip-path="url(#{i})">{g}</g>\n{path(d)}'
def limb(d, w, c): return line(d, INK, w + 20) + line(d, c, w)

# ---- heads -----------------------------------------------------------------
base = (f'<ellipse cx="184" cy="312" rx="20" ry="30" fill="{SKIN}" {L}/>'
        f'<ellipse cx="416" cy="312" rx="20" ry="30" fill="{SKIN}" {L}/>\n'
        + path('M186 290C186 200 232 150 300 150S414 200 414 290C414 390 366 450 300 450S186 390 186 290Z', SKIN))
def fluffy(cx, cy, r, k, b):
    return circ(cx, cy, r, INK) + ''.join(
        circ(cx + r * math.cos(a), cy + r * math.sin(a), b, INK) for a in (2 * math.pi * i / k for i in range(k)))
CAP = 'M184 290C172 180 226 134 300 134S428 180 416 290C410 250 396 226 376 214Q300 190 224 214C204 226 190 250 184 290Z'

svg('head/bald', 600, 600, base)
svg('head/low_cut', 600, 600, base,
    path('M184 282C176 180 230 138 300 138S424 180 416 282C408 250 400 226 384 214H216C200 226 192 250 184 282Z', INK, ''),
    *[line(d, SKIN, 4, 0.3) for d in ('M226 196Q300 168 374 196', 'M238 178Q300 152 362 178', 'M256 162Q300 144 344 162')])
svg('head/afro', 600, 600, fluffy(300, 212, 150, 22, 30), base, path(CAP, INK, ''))
svg('head/afro_puffs', 600, 600, fluffy(160, 158, 62, 12, 24), fluffy(440, 158, 62, 12, 24), base, path(CAP, INK, ''),
    line('M300 203V136', SKIN, 6),
    line('M196 186L216 208', GOLD, 14), line('M404 186L384 208', GOLD, 14))
svg('head/cornrows_bun', 600, 600, circ(300, 92, 54, INK), base, path(CAP, INK, ''),
    *[line(f'M{x} {y}Q{(x + 300) / 2 + dx} {y - 48} {300 + (x - 300) * .16:.0f} 138', SKIN, 6)
      for x, y, dx in ((206, 236, -24), (238, 211, -14), (274, 204, -5), (326, 204, 5), (362, 211, 14), (394, 236, 24))],
    line('M262 128Q300 146 338 128', GOLD, 12),
    line('M272 92Q300 64 328 92', SKIN, 4, 0.3), line('M280 110Q300 90 320 110', SKIN, 4, 0.3))

def braid(x0, y0, x1, y1):
    k = 13
    s = ''
    for i in range(k):
        t = i / (k - 1)
        x = x0 + (x1 - x0) * (1 - (1 - t) ** 2); y = y0 + (y1 - y0) * t
        s += f'<ellipse cx="{n(x)}" cy="{n(y)}" rx="12" ry="17" fill="{INK}"/>'
    return s + circ(x1, y1 + 20, 10, GOLD, f'stroke="{INK}" stroke-width="5"')
svg('head/box_braids', 600, 600,
    path('M300 112C200 112 156 190 162 330H438C444 190 400 112 300 112Z', INK, ''),
    *[braid(x, 250, e, f) for x, e, f in ((196, 182, 520), (176, 152, 540), (164, 122, 524),
                                          (404, 418, 520), (424, 448, 540), (436, 478, 524))],
    base, path('M184 290C160 170 220 112 300 112S440 170 416 290C410 250 388 222 300 196C212 222 190 250 184 290Z', INK, ''),
    line('M300 194V118', SKIN, 6),
    *[line(d, SKIN, 5) for d in ('M262 205Q250 160 264 124', 'M226 222Q206 176 226 140', 'M338 205Q350 160 336 124', 'M374 222Q394 176 374 140')])

# Duku: wax-print style cloth (a generic print, not a named one)
def wax(x0, y0, w, h, s=62):
    out = rect(x0, y0, w, h, '#0F7C86')
    for j in range(int(h / s) + 2):
        for i in range(int(w / s) + 2):
            x = x0 + i * s + (s / 2 if j % 2 else 0); y = y0 + j * s * .86
            out += circ(x, y, 22, '#F28C28') + circ(x, y, 14, CREAM) + circ(x, y, 7, RED)
            out += circ(x + s / 2, y, 4, CREAM)
    return out
WRAP = 'M178 286C152 170 196 92 300 84S448 170 422 286C410 246 384 226 300 214C216 226 190 246 178 286Z'
svg('head/duku', 600, 600, base,
    clip('l', 'M292 112C232 92 196 40 226 22C262 4 304 52 308 104Z', wax(180, 0, 140, 130)),
    clip('r', 'M308 112C372 98 428 60 404 30C376 4 316 44 300 104Z', wax(290, 4, 140, 130)),
    clip('w', WRAP, wax(130, 70, 340, 230)),
    line('M196 226Q250 160 296 128', INK, 7), line('M404 226Q350 160 304 128', INK, 7),
    line('M236 214Q276 170 298 132', INK, 6), line('M364 214Q324 170 302 132', INK, 6),
    clip('k', 'M268 100Q300 78 332 100Q344 126 300 140Q256 126 268 100Z', wax(262, 84, 80, 60, 50)))

# ---- faces -----------------------------------------------------------------
dot = lambda x, y, r: circ(x, y, r, INK)
teeth = lambda d: path(d, SKIN)
nose = line('M278 322C262 336 270 354 286 349Q300 360 314 349C330 354 338 336 322 322', INK, 9)
lip = lambda d: f'<path d="{d}" fill="{INK}" fill-opacity="0.22"/>'
brows = line('M228 266Q248 252 270 262', INK, 9) + line('M330 262Q352 252 372 266', INK, 9)
eyes = dot(250, 296, 12) + dot(350, 296, 12)
shut = line('M232 298Q250 282 268 298') + line('M332 298Q350 282 368 298')
wide = ''.join(circ(x, 294, 22, SKIN, L) + dot(x, 294, 9) for x in (250, 350))
for name, e, m in [
    ('smile', eyes + brows, lip('M256 388Q280 372 300 380Q320 372 344 388Q300 434 256 388Z') + line('M256 388Q300 412 344 388')),
    ('grin', eyes + brows, teeth('M248 380H352Q342 424 300 424T248 380Z')),
    ('laugh', shut + brows, teeth('M246 378H354Q346 434 300 434T246 378Z')),
    ('sad', eyes + line('M230 268L264 254', INK, 9) + line('M370 268L336 254', INK, 9),
     lip('M262 410Q300 370 338 410Q300 420 262 410Z') + line('M262 410Q300 384 338 410')),
    ('shocked', wide + line('M228 252Q250 236 272 250', INK, 9) + line('M328 250Q350 236 372 252', INK, 9),
     f'<ellipse cx="300" cy="402" rx="19" ry="24" fill="{INK}"/>'),
    ('smug', eyes + line('M228 270H270') + line('M330 270H372'), lip('M264 396Q300 382 344 378Q324 420 264 396Z') + line('M264 396Q316 406 344 378')),
    ('thinking', dot(258, 290, 12) + dot(358, 290, 12) + line('M228 268Q248 260 270 266', INK, 9) + line('M330 254Q352 240 374 254', INK, 9),
     lip('M270 396Q300 378 330 396Q300 416 270 396Z') + line('M274 397H328')),
    ('eyes_closed', line('M232 294Q250 310 268 294') + line('M332 294Q350 310 368 294') + brows,
     lip('M260 390Q280 374 300 382Q320 374 340 390Q300 430 260 390Z') + line('M260 390Q300 410 340 390')),
]:
    svg(f'face/{name}', 600, 600, e, nose, m)

# ---- Krobo beads -----------------------------------------------------------
def strand(x0, y0, depth, k, r, off):
    s = ''
    for i in range(k):
        t = i / (k - 1)
        x = x0 + (600 - 2 * x0) * t; y = y0 + depth * (1 - (2 * t - 1) ** 2)
        c, d = [(GOLD, RED), ('#2463B0', CREAM), (CREAM, GREEN), (RED, GOLD)][(min(i, k - 1 - i) + off) % 4]
        s += circ(x, y, r, c, f'stroke="{INK}" stroke-width="6"') + circ(x, y, r * .38, d)
    return s
svg('accessories/krobo_beads', 600, 600, strand(250, 474, 42, 8, 11, 2), strand(230, 488, 72, 10, 14, 0))

# ---- cloth -----------------------------------------------------------------
def kente(x0, y0, w, h, s=54, b=62):
    """Narrow strips sewn side by side: striped warp alternating with weft blocks."""
    out = rect(x0, y0, w, h, GOLD)
    for i in range(math.ceil(w / s)):
        x = x0 + i * s
        for c, q in ((GREEN, .12), (RED, .36), (NIGHT, .48), (RED, .6), (GREEN, .82)):
            out += rect(x + s * q, y0, s * .075, h, c)
        for j in range(math.ceil(h / b)):
            y = y0 + j * b
            if (i + j) % 2: continue
            if (i // 2 + j) % 2:
                for q, c in enumerate((GREEN, GOLD, RED, GOLD, NIGHT, GOLD, GREEN)):
                    out += rect(x, y + q * b / 7, s, b / 7 + .5, c)
            else:
                out += rect(x, y, s, b, NIGHT)
                for q, f in enumerate((.25, .6, .95, .6, .25)):
                    out += rect(x + s * (1 - f) / 2, y + 6 + q * (b - 12) / 5, s * f, (b - 12) / 5 + .5, RED if q == 2 else GOLD)
        out += rect(x - 1.5, y0, 3, h, NIGHT)
    return out

fold = lambda *ds: ''.join(line(d, NIGHT, 8, 0.55) for d in ds)
neck = lambda c: path(f'M{c - 52} 0V170H{c + 52}V0Z', SKIN)

CHEST = 'M348 122C300 140 220 150 170 190C120 232 110 420 104 660H696C690 420 680 232 630 190C580 150 500 140 452 122Q400 190 348 122Z'
WRAPPED = 'M150 300C250 300 372 250 440 118C520 138 596 150 640 190C690 240 698 420 704 660H112C120 520 130 390 150 300Z'
OVER = 'M440 118C510 136 560 144 604 164C600 330 560 500 520 660H330C420 500 470 320 440 118Z'
svg('body/kente_cloth', 800, 640, neck(400), path(CHEST, SKIN), path('M336 152Q366 178 388 180M464 152Q434 178 412 180'),
    clip('w', WRAPPED, kente(0, 0, 900, 1000, 70, 80), 'rotate(-14 400 400)'),
    clip('o', OVER, kente(200, 0, 600, 900, 70, 80), 'rotate(16 450 400)'),
    fold('M500 150C512 320 470 500 420 640', 'M556 162C556 330 516 500 472 640', 'M180 350C240 350 300 330 350 300', 'M160 450C220 452 290 430 350 390', 'M640 260C656 380 650 520 640 640'))

def fugu(x0, y0, w, h, s=46):
    """Hand-woven strips, in the indigo and white of northern smocks."""
    out = rect(x0, y0, w, h, CREAM)
    for i in range(math.ceil(w / s)):
        x = x0 + i * s
        if i % 2:
            out += rect(x, y0, s, h, '#26345F') + rect(x + s * .46, y0, 4, h, CREAM)
        else:
            out += ''.join(rect(x + s * q, y0, 5, h, c) for q, c in ((.2, '#26345F'), (.45, NIGHT), (.7, '#26345F')))
    return out
def embroidery(cx, y):
    """Round neckline with a worked placket."""
    pl = f'M{cx - 24} {y + 34}H{cx + 24}V{y + 158}L{cx} {y + 182}L{cx - 24} {y + 158}Z'
    return (path(pl, CREAM) + line(f'M{cx} {y + 44}V{y + 150}', NIGHT, 6)
            + ''.join(line(f'M{cx - 13} {y + q}L{cx} {y + q + 10}L{cx + 13} {y + q}', RED, 5) for q in range(58, 150, 22))
            + line(f'M{cx - 60} {y - 14}Q{cx} {y + 76} {cx + 60} {y - 14}', INK, 30)
            + line(f'M{cx - 60} {y - 14}Q{cx} {y + 76} {cx + 60} {y - 14}', CREAM, 14)
            + f'<path d="M{cx - 60} {y - 14}Q{cx} {y + 76} {cx + 60} {y - 14}" fill="none" stroke="{RED}" stroke-width="6" stroke-dasharray="8 10"/>')
SM = 'M340 124C290 142 240 152 206 176L190 660H610L594 176C560 152 510 142 460 124Q400 200 340 124Z'
SL = 'M212 172C150 190 96 270 50 420C40 470 38 560 40 660H196L222 330Z'
SRT = 'M588 172C650 190 704 270 750 420C760 470 762 560 760 660H604L578 330Z'
svg('body/fugu', 800, 640, neck(400),
    clip('l', SL, fugu(-200, -100, 900, 1000), 'rotate(14 200 400)'), clip('r', SRT, fugu(100, -100, 900, 1000), 'rotate(-14 600 400)'),
    clip('m', SM, fugu(170, 60, 460, 620)), embroidery(400, 136))

TEE = 'M348 122C300 140 220 150 170 190C120 232 110 420 104 660H696C690 420 680 232 630 190C580 150 500 140 452 122Q400 200 348 122Z'
svg('body/tee', 800, 640, neck(400), path(TEE, GOLD), line('M346 136Q400 216 454 136', INK, 6),
    line('M196 420C206 500 204 580 200 640', INK, 8), line('M604 420C594 500 596 580 600 640', INK, 8))

# ---- poses -----------------------------------------------------------------
def sandal(x, y, s):
    return (path(f'M{x - 34 * s} {y - 16}Q{x - 30 * s} {y - 62} {x + 12 * s} {y - 58}Q{x + 88 * s} {y - 40} {x + 88 * s} {y - 16}Z', SKIN)
            + path(f'M{x - 44 * s} {y - 16}H{x + 98 * s}V{y}H{x - 44 * s}Z', NIGHT)
            + path(f'M{x + 8 * s} {y - 60}Q{x + 34 * s} {y - 64} {x + 62 * s} {y - 42}L{x + 56 * s} {y - 18}H{x + 22 * s}Z', RED)
            + circ(x + 38 * s, y - 38, 6, GOLD))
hand = lambda x, y, s: limb(f'M{x} {y}L{x + 14 * s} {y + 26}', 22, SKIN)

ROBE = 'M338 318C420 316 504 250 540 122C600 134 642 146 664 178C716 240 744 420 742 640C736 840 722 1040 706 1196Q520 1226 318 1196C300 900 300 560 338 318Z'
ROLL = 'M540 122C590 132 626 142 654 166C664 330 650 560 600 760C570 880 540 940 500 1010C470 900 500 700 528 520C552 360 552 240 540 122Z'
svg('pose/standing/kente_cloth', 1000, 1300, sandal(430, 1284, -1), sandal(590, 1284, 1), neck(500),
    path('M448 122C400 132 360 142 336 176L338 420H664V176C640 142 600 132 552 122Q500 176 448 122Z', SKIN),
    clip('w', ROBE, kente(0, -100, 1000, 1500, 88, 100), 'rotate(-7 500 700)'),
    clip('o', ROLL, kente(300, 0, 600, 1200, 88, 100), 'rotate(13 560 500)'),
    fold('M584 150C604 330 590 560 540 780', 'M626 170C636 360 612 600 566 800', 'M352 420C400 418 440 404 480 380',
         'M332 620C390 626 450 600 490 560', 'M400 1190C410 1060 440 960 480 900', 'M560 1200C580 1100 600 980 640 860', 'M700 420C704 560 690 700 660 800'),
    hand(318, 618, 1), limb('M350 210L304 420L316 610', 54, SKIN),
    line('M292 560L338 560', INK, 26), line('M292 560L338 560', GOLD, 12))

S0 = 'M446 124C400 134 372 142 352 160C340 360 300 620 262 800Q320 840 380 806Q440 846 500 808Q560 846 620 806Q680 840 738 800C700 620 660 360 648 160C628 142 600 134 554 124Q500 196 446 124Z'
A1 = 'M356 158C300 176 262 260 214 420L180 560L304 600L356 420Z'
A2 = 'M644 158C700 176 738 260 786 420L820 560L696 600L644 420Z'
svg('pose/standing/fugu', 1000, 1300,
    limb('M430 780L424 1200', 90, '#26345F'), limb('M570 780L576 1200', 90, '#26345F'),
    sandal(424, 1284, -1), sandal(576, 1284, 1), neck(500),
    hand(240, 636, 1), hand(760, 636, -1), limb('M262 520L242 630', 50, SKIN), limb('M738 520L758 630', 50, SKIN),
    clip('l', A1, fugu(-100, 0, 700, 800), 'rotate(17 280 400)'), clip('r', A2, fugu(400, 0, 700, 800), 'rotate(-17 720 400)'),
    clip('m', S0, fugu(201, 80, 598, 800)), fold('M380 560L350 800', 'M500 580V800', 'M620 560L650 800'), embroidery(500, 138))

DENIM = '#27446B'
shoe = lambda x, y, s: path(f'M{x - 38 * s} {y}V{y - 46}H{x + 34 * s}Q{x + 90 * s} {y - 34} {x + 92 * s} {y}Z', '#5A3A22')
shirt = lambda b: path(f'M448 122C400 132 360 142 336 176L350 {b}H650L664 176C640 142 600 132 552 122Q500 190 448 122Z', GOLD)
sleeves = lambda *ds: ''.join(limb(d, 74, GOLD) for d in ds)
svg('pose/standing/standing', 1000, 1300,
    limb('M430 660L420 1210', 84, DENIM), limb('M570 660L580 1210', 84, DENIM), shoe(420, 1280, -1), shoe(580, 1280, 1), neck(500),
    hand(318, 600, 1), hand(682, 600, -1),
    limb('M342 206L300 420L316 596', 54, SKIN), limb('M658 206L700 420L684 596', 54, SKIN),
    sleeves('M352 190L316 340', 'M648 190L684 340'), shirt(700))
svg('pose/sitting/sitting', 1000, 1000,
    f'<rect x="290" y="640" width="420" height="340" rx="16" fill="#B9794A" {L}/>', neck(500), shirt(660),
    limb('M430 660L380 700L390 900', 84, DENIM), limb('M570 660L620 700L610 900', 84, DENIM), shoe(390, 980, -1), shoe(610, 980, 1),
    limb('M342 206L290 420L390 630', 54, SKIN), limb('M658 206L710 420L610 630', 54, SKIN),
    sleeves('M352 196L314 330', 'M648 196L686 330'))
(root / 'body/stripes.svg').unlink(missing_ok=True)
