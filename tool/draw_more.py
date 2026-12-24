"""Draws the second art set. Run from the package root:

    python tool/draw_more.py .

It redraws the first set too (draw.py), so hand edits to the SVGs are lost.
"""
from draw import *

GREY, DENIM2, WHITE, SOLE = '#B9B4AC', '#4F7FB5', '#FAFAFA', '#EFEAE0'
BLUE = '#26345F'

# ---- prints (generic, not named cloths) --------------------------------------
def poly(pts, c): return '<path d="M' + 'L'.join(f'{n(x)} {n(y)}' for x, y in pts) + f'Z" fill="{c}"/>'
def grid(x0, y0, w, h, s):
    for j in range(int(h / s) + 2):
        for i in range(int(w / s) + 2):
            yield x0 + i * s + (s / 2 if j % 2 else 0), y0 + j * s
def diamonds(x0, y0, w, h, s=76, base='#E4572E', a=CREAM, b=BLUE, c=GOLD):
    out = rect(x0, y0, w, h, base)
    for x, y in grid(x0, y0, w, h, s):
        for r, col in ((.44, a), (.3, b), (.14, c)):
            out += poly([(x, y - s * r), (x + s * r, y), (x, y + s * r), (x - s * r, y)], col)
    return out
def fans(x0, y0, w, h, s=80, base='#5B2A86', a=GOLD, b='#E84C88', c=CREAM):
    out = rect(x0, y0, w, h, base)
    for x, y in grid(x0, y0, w, h, s):
        for r, col in ((.42, a), (.3, b), (.16, c)):
            q = s * r
            out += f'<path d="M{n(x - q)} {n(y)}A{n(q)} {n(q)} 0 0 1 {n(x + q)} {n(y)}Z" fill="{col}"/>'
        out += circ(x, y + s * .2, 5, c)
    return out
def rings(x0, y0, w, h, s=78, base='#123C69', a=GOLD, b='#D7263D', c=CREAM):
    out = rect(x0, y0, w, h, base)
    for x, y in grid(x0, y0, w, h, s):
        out += circ(x, y, s * .34, a) + circ(x, y, s * .22, b) + circ(x, y, s * .1, c)
    return out

STAR = [(math.sin(i * math.pi / 5) * (1 if i % 2 == 0 else .42), -math.cos(i * math.pi / 5) * (1 if i % 2 == 0 else .42)) for i in range(10)]
def star(x, y, r, c=NIGHT): return poly([(x + a * r, y + b * r) for a, b in STAR], c)

# ---- heads -------------------------------------------------------------------
FADE = 'M184 282C176 180 230 138 300 138S424 180 416 282C408 250 400 226 384 214H216C200 226 192 250 184 282Z'
def head(name, *parts): svg(f'head/{name}', 600, 600, *parts)

head('high_top', base, path('M184 284C180 250 186 228 190 206L172 66Q300 34 428 66L410 206C414 228 420 250 416 284C408 250 400 226 384 214H216C200 226 192 250 184 284Z', INK, ''),
     line('M214 92L222 184', SKIN, 4, .25), line('M258 80L262 184', SKIN, 4, .25), line('M342 80L338 184', SKIN, 4, .25), line('M386 92L378 184', SKIN, 4, .25))
loc = lambda d: line(d, INK, 25)
head('locs', path('M300 104C190 104 150 190 164 320H436C450 190 410 104 300 104Z', INK, ''),
     *[loc(d) for d in ('M196 230Q150 330 186 470', 'M182 220Q108 330 146 520', 'M176 210Q80 320 104 480',
                        'M404 230Q450 330 414 470', 'M418 220Q492 330 454 520', 'M424 210Q520 320 496 480')],
     base, path('M184 290C162 168 222 110 300 110S438 168 416 290C410 250 392 224 372 210H228C208 224 190 250 184 290Z', INK, ''),
     *[loc(d) for d in ('M236 200L222 236', 'M272 196L266 226', 'M308 196L312 222', 'M344 196L354 228', 'M374 200L386 238')],
     *[line(d, SKIN, 4, .3) for d in ('M250 196Q246 150 276 122', 'M290 192Q286 150 296 120', 'M328 192Q334 150 318 120', 'M360 196Q362 150 332 122')],
     *[line(d, GOLD, 9) for d in ('M126 428L150 424', 'M451 424L474 428')])
knot = lambda x, y, r: circ(x, y, r, INK) + line(f'M{x - r * .5:.0f} {y}Q{x} {y - r * .8:.0f} {x + r * .5:.0f} {y}', SKIN, 4, .35)
head('bantu_knots', knot(190, 176, 32), knot(410, 176, 32), knot(238, 122, 35), knot(362, 122, 35), knot(300, 100, 38), base, path(CAP, INK, ''),
     *[line(d, SKIN, 5) for d in ('M214 220Q226 190 214 170', 'M262 206Q270 176 266 142', 'M338 206Q330 176 334 142', 'M386 220Q374 190 386 170')])
head('short_twists', *[line(f'M{300 + 96 * math.cos(a):.0f} {216 - 70 * math.sin(a):.0f}L{300 + (150 + 12 * (i % 2)) * math.cos(a):.0f} {212 - (134 + 14 * (i % 2)) * math.sin(a):.0f}', INK, 27)
                       for i, a in enumerate(math.pi * (k - .3) / 12.4 for k in range(14))],
     base, path(CAP, INK, ''), *[line(d, INK, 24) for d in ('M232 200L222 234', 'M264 196L262 226', 'M300 196V222', 'M336 196L338 226', 'M368 200L378 234')])
HONEY = '#D0902F'
def curls(pts, r, c): return ''.join(circ(x, y, r + 8, INK) for x, y in pts) + ''.join(circ(x, y, r, c) for x, y in pts)
TOP = [(222, 178), (252, 142), (294, 124), (338, 130), (376, 156), (388, 190), (256, 184), (300, 166), (344, 174), (322, 196), (278, 198)]
head('blonde_curls', base, path(FADE, INK, ''), curls(TOP, 25, HONEY),
     *[line(f'M{x - 9} {y + 3}Q{x} {y - 12} {x + 10} {y + 1}', '#8A5A17', 5) for x, y in TOP])
head('ponytail', path('M304 130C300 44 420 40 452 120C500 220 440 290 492 400C510 450 470 490 446 470C456 410 404 380 400 290C396 220 400 150 330 140Z', INK, ''), base, path(CAP, INK, ''),
     *[line(d, SKIN, 4, .3) for d in ('M220 206Q250 160 300 138', 'M262 200Q280 168 310 140', 'M380 206Q360 164 322 140', 'M430 130Q466 220 430 290')], line('M290 128L344 122', GOLD, 14))
head('bob', path('M300 100C182 100 142 190 144 320L134 446Q186 470 230 440V300H370V440Q414 470 466 446L456 320C458 190 418 100 300 100Z', INK, ''), base,
     path('M182 306C164 168 222 114 300 114S436 168 418 306L402 246Q300 232 198 246Z', INK, ''), line('M220 160Q300 112 372 152', SKIN, 5, .3))
WAVE = '#4A1F24'
head('long_waves', path('M300 98C176 98 138 196 150 290C104 344 152 390 118 442C92 494 142 522 130 566Q190 586 232 552C214 500 244 470 230 420V300H370V420C356 470 386 500 368 552Q410 586 470 566C458 522 508 494 482 442C448 390 496 344 450 290C462 196 424 98 300 98Z', WAVE), base,
     path('M184 306C162 164 226 110 306 110S440 166 416 306C412 252 390 214 344 186C300 232 216 236 184 306Z', WAVE),
     *[line(d, '#7A3A40', 6) for d in ('M166 330Q140 400 160 450', 'M434 330Q460 400 440 450', 'M222 190Q262 150 320 146')])
head('durag', path('M392 226C450 240 470 330 452 420L416 404C430 330 412 280 384 250Z', '#7B2D8B'), base,
     path('M184 284C168 168 226 118 300 118S432 168 416 284C408 250 396 232 380 220Q300 196 220 220C204 232 192 250 184 284Z', '#7B2D8B'),
     line('M300 206V122', '#5A1D68', 7), line('M190 252Q300 186 410 252', '#5A1D68', 9))
head('bucket_hat', base, clip('c', 'M206 206L224 92Q300 68 376 92L394 206Q300 182 206 206Z', rings(190, 60, 220, 150, 66)),
     clip('b', 'M204 194Q300 166 396 194L462 250Q300 206 138 250Z', rings(130, 160, 340, 100, 66, GOLD, '#123C69', RED)))
head('snapback', base, path(FADE, INK, ''), path('M184 232C174 122 236 84 300 84S426 122 416 232Q300 196 184 232Z', RED), line('M300 198V88', NIGHT, 4, .5), line('M236 208Q230 130 290 88', NIGHT, 4, .5), line('M364 208Q370 130 310 88', NIGHT, 4, .5),
     circ(300, 152, 36, GOLD), star(300, 154, 27), path('M188 230Q300 192 412 230Q430 252 400 250Q300 226 200 250Q170 252 188 230Z', NIGHT), circ(300, 86, 9, NIGHT))
head('beanie', base, path('M188 226C176 112 236 70 300 70S424 112 412 226Z', GREEN), path('M180 204Q300 172 420 204V250Q300 218 180 250Z', GREEN),
     *[line(f'M{x} {y}V{y + 30}', '#075431', 6) for x, y in ((206, 206), (234, 200), (262, 196), (290, 194), (318, 194), (346, 197), (374, 202), (398, 208))], line('M240 176Q244 120 276 92', '#075431', 6), line('M360 176Q356 120 324 92', '#075431', 6))
head('hijab', base, f'<path fill-rule="evenodd" d="M300 108C186 108 148 210 160 330C166 420 116 480 132 566Q300 610 468 566C484 480 434 420 440 330C452 210 414 108 300 108ZM300 188C226 188 206 244 208 306C210 386 250 438 300 438S390 386 392 306C394 244 374 188 300 188Z" fill="#B5446E" {L}/>',
     line('M184 430Q290 520 440 500', '#82294A', 7), line('M176 490Q290 560 420 560', '#82294A', 7), line('M214 196Q250 152 304 148', '#82294A', 7))
head('fugu_cap', base, path(FADE, INK, ''), clip('c', 'M188 224L194 112Q300 72 406 112L412 224Q300 186 188 224Z', fugu(184, 70, 240, 170, 34)), line('M192 214Q300 176 408 214', NIGHT, 16), line('M192 214Q300 176 408 214', GOLD, 6))
head('high_duku', base, clip('w', 'M178 288C132 168 150 60 246 34C330 8 440 34 446 132C450 204 432 250 422 288C410 246 384 226 300 214C216 226 190 246 178 288Z', diamonds(120, 0, 340, 300, 72, '#8E1F4D', GOLD, GREEN, CREAM)),
     *[line(d, INK, 7) for d in ('M184 250Q270 150 438 112', 'M418 254Q340 176 168 152', 'M170 110Q280 104 404 48')])
head('gold_headband', fluffy(300, 146, 96, 16, 26), base, path(CAP, INK, ''), line('M188 238Q300 160 412 238', INK, 46), line('M188 238Q300 160 412 238', '#2A2140', 32),
     *[poly([(x, y - 17), (x + 13, y), (x, y + 17), (x - 13, y)], GOLD) for x, y in ((206, 226), (252, 206), (348, 206), (394, 226))], circ(300, 196, 22, GOLD, f'stroke="{INK}" stroke-width="5"'), circ(300, 196, 9, RED))
head('grey_low_cut', base, path(FADE, GREY), *[line(d, '#8F8A82', 5) for d in ('M230 192Q300 166 370 192', 'M252 170Q300 154 348 170')])
head('grey_bun', circ(300, 98, 50, GREY, L), base, path(CAP, GREY), *[line(d, '#8F8A82', 5) for d in ('M222 204Q250 164 296 144', 'M262 196Q276 168 298 148', 'M378 204Q350 164 304 144', 'M338 196Q324 168 302 148', 'M274 96Q300 70 326 96')])

# ---- faces -------------------------------------------------------------------
def face(name, e, m): svg(f'face/{name}', 600, 600, e, nose, m)
face('wink', dot(250, 296, 12) + line('M332 300Q350 284 370 300') + brows, teeth('M250 384Q300 396 350 380Q340 424 300 424T250 384Z'))
face('angry', eyes + line('M226 252L272 272') + line('M374 252L328 272'), teeth('M256 390H344V414H256Z') + line('M285 392V412', INK, 6) + line('M315 392V412', INK, 6))
face('tongue_out', shut + brows, path('M250 382H350Q340 420 300 420T250 382Z', INK) + path('M280 400H320V426Q300 450 280 426Z', '#E05A6B', f'stroke="{INK}" stroke-width="7" {R}'))
face('kiss', line('M232 294Q250 310 268 294') + line('M332 294Q350 310 368 294') + brows, path('M284 384Q300 374 316 386Q304 396 316 406Q300 418 284 408Q292 396 284 384Z', '#C8414F', f'stroke="{INK}" stroke-width="7" {R}'))
LASH = ''.join(line(d, INK, 7) for d in ('M230 290L218 280', 'M236 280L228 268', 'M370 290L382 280', 'M364 280L372 268'))
face('glam', line('M230 294Q250 272 270 294') + dot(250, 298, 11) + line('M330 294Q350 272 370 294') + dot(350, 298, 11) + LASH + line('M226 254Q248 238 272 250', INK, 9) + line('M328 250Q352 238 374 254', INK, 9),
     path('M256 390Q280 372 300 382Q320 372 344 390Q300 432 256 390Z', '#B3203A', f'stroke="{INK}" stroke-width="7" {R}') + line('M262 391Q300 400 338 391', INK, 6))
face('wise', eyes + line('M228 264Q248 252 270 262', GREY, 12) + line('M330 262Q352 252 372 264', GREY, 12) + ''.join(line(d, INK, 5, .5) for d in ('M262 226Q300 218 338 226', 'M272 208Q300 202 328 208', 'M236 320Q250 328 264 320', 'M336 320Q350 328 364 320', 'M246 360Q234 380 240 400', 'M354 360Q366 380 360 400')),
     lip('M262 390Q300 376 338 390Q300 422 262 390Z') + line('M262 390Q300 408 338 390'))

# ---- facial hair -------------------------------------------------------------
BEARD = 'M188 330C194 410 240 462 300 462S406 410 412 330C398 362 376 366 350 362Q300 352 250 362C224 366 202 362 188 330ZM244 372H356Q346 436 300 436T244 372Z'
hair = lambda name, *p: svg(f'facial-hair/{name}', 600, 600, *p)
TASH = 'M242 376Q270 354 300 364Q330 354 358 376Q330 380 300 374Q270 380 242 376Z'
hair('moustache', path(TASH, INK, f'stroke="{INK}" stroke-width="5" {R}'))
hair('goatee', path('M264 430Q300 420 336 430Q340 466 300 470Q260 466 264 430Z', INK, ''), path(TASH, INK, ''))
hair('stubble', f'<path fill-rule="evenodd" d="{BEARD}" fill="{INK}" fill-opacity="0.3"/>')
hair('grey_beard', f'<path fill-rule="evenodd" d="M188 330C190 430 236 496 300 496S410 430 412 330C398 362 376 366 350 362Q300 352 250 362C224 366 202 362 188 330ZM244 372H356Q346 436 300 436T244 372Z" fill="{GREY}" stroke="{INK}" stroke-width="7" {R}/>')

# ---- accessories -------------------------------------------------------------
acc = lambda name, *p: svg(f'accessories/{name}', 600, 600, *p)
HOOPS = ''.join(circ(x, 366, 22, 'none', f'stroke="{INK}" stroke-width="15"') + circ(x, 366, 22, 'none', f'stroke="{GOLD}" stroke-width="7"') for x in (178, 422))
acc('gold_hoops', HOOPS)
acc('beads_and_hoops', HOOPS, strand(250, 474, 42, 8, 11, 2), strand(230, 488, 72, 10, 14, 0))
LENS = ('M204 272H290Q294 336 250 338Q206 338 204 272Z', 'M310 272H396Q394 338 350 338Q306 336 310 272Z')
acc('sunglasses', *[path(d, NIGHT) for d in LENS], line('M290 280Q300 272 310 280'), line('M204 280L186 276'), line('M396 280L414 276'), line('M224 288L240 312', '#8C90B5', 6), line('M330 288L346 312', '#8C90B5', 6))
acc('square_glasses', *[f'<rect x="{x}" y="262" width="84" height="66" rx="14" fill="none" stroke="{c}" stroke-width="{w}"/>' for x in (206, 310) for c, w in ((INK, 17), ('#B5651D', 8))], line('M290 288H310'), line('M204 284L186 280'), line('M396 284L414 280'))
acc('gold_chain', line('M246 474Q250 548 300 552Q350 548 354 474', INK, 18), line('M246 474Q250 548 300 552Q350 548 354 474', GOLD, 8), circ(300, 566, 19, GOLD, f'stroke="{INK}" stroke-width="6"'), star(300, 567, 12))
acc('headphones', line('M172 296C146 48 454 48 428 296', INK, 34), line('M172 296C146 48 454 48 428 296', RED, 16),
    *[f'<rect x="{x}" y="262" width="48" height="96" rx="22" fill="{RED}" {L}/>' for x in (144, 408)], line('M168 290V330', CREAM, 8), line('M432 290V330', CREAM, 8))

# ---- clothes: one drawing of the front, used on the bust and the figure ------
ARMS = line('M196 420C206 500 204 580 200 640', INK, 8) + line('M604 420C594 500 596 580 600 640', INK, 8)
def fill(i, d, f): return path(d, f) if isinstance(f, str) else clip(i, d, f(d))
def area(pattern, *a):
    """A print covering the clip path it is used in."""
    def f(d):
        x0, y0, x1, y1 = bounds(d)
        # From a fixed corner, so the print runs on from one piece to the next.
        return pattern(0, 60, x1 + 10, y1 - 50, *a)
    return f
PT = lambda b: f'M448 122C400 132 360 142 336 176L350 {b}H650L664 176C640 142 600 132 552 122Q500 190 448 122Z'

def bust(name, f, front, behind='', arms=ARMS):
    svg(f'body/{name}', 800, 640, behind, neck(400), fill('t', TEE, f), arms, front)
def shift(s): return f'<g transform="translate(100 0)">{s}</g>'

collar = lambda c: path('M346 126L400 200L352 246L318 150Z', c) + path('M454 126L400 200L448 246L482 150Z', c)
buttons = lambda ys, c=CREAM: ''.join(circ(400, y, 7, c, f'stroke="{INK}" stroke-width="4"') for y in ys)
band = lambda c, w=14: line('M344 128Q400 220 456 128', INK, w + 16) + line('M344 128Q400 220 456 128', c, w)
CF = line('M400 200V654', INK, 7)
F_SHIRT = CF + collar(CREAM) + buttons((290, 380, 470, 560))
F_HOOD = band('#3B4A5A', 30) + line('M366 196L360 296', CREAM, 9) + line('M434 196L440 300', CREAM, 9) + path('M312 500H488L520 610H280Z', '#4C6075', f'stroke="{INK}" stroke-width="8" {R}')
F_JERSEY = band(RED, 10) + ''.join(rect(270, 236 + k * 16, 260, 16, c) for k, c in enumerate((RED, GOLD, GREEN))) + star(400, 356, 46)
F_TEE = band(NIGHT, 6) + ''.join(circ(400, 290, r, 'none', f'stroke="{GOLD}" stroke-width="10"') for r in (20, 42, 64))
F_KAFTAN = path('M372 190H428V440L400 470L372 440Z', '#1E4E42', f'stroke="{GOLD}" stroke-width="7" {R}') + ''.join(line(f'M384 {y}L400 {y + 14}L416 {y}', GOLD, 6) for y in range(222, 430, 32)) + band(GOLD, 12)
F_DENIM = path('M356 130L400 196L444 130L470 654H330Z', WHITE, f'stroke="{INK}" stroke-width="8" {R}') + collar('#3B6596') + ''.join(f'<rect x="{x}" y="280" width="62" height="62" rx="6" fill="none" stroke="{GOLD}" stroke-width="5"/>' for x in (252, 486)) + line('M322 250L318 650', GOLD, 5) + line('M478 250L482 650', GOLD, 5)
TIE = path('M384 200H416L410 230L428 400L400 432L372 400L390 230Z', GOLD, f'stroke="{INK}" stroke-width="7" {R}') + ''.join(line(f'M{a} {y}H{800 - a}', c, 9) for a, y, c in ((390, 250, RED), (387, 276, GREEN), (385, 302, NIGHT), (383, 328, RED), (381, 354, GREEN), (379, 380, NIGHT)))
F_BLAZER = path('M350 126L400 196L450 126L440 430L400 480L360 430Z', WHITE, f'stroke="{INK}" stroke-width="8" {R}') + TIE + path('M344 124L316 220L346 232L336 270L400 482L352 250Z', '#34457A') + path('M456 124L484 220L454 232L464 270L400 482L448 250Z', '#34457A') + line('M400 482V654', INK, 7) + buttons((530, 590), GOLD) + poly([(496, 300), (530, 294), (530, 306), (500, 314)], GOLD)
F_TRACK = line('M400 180V654', CREAM, 8) + band(CREAM, 22) + circ(480, 290, 16, GOLD) + star(480, 291, 12)

bust('ankara_shirt', area(diamonds), F_SHIRT)
bust('hoodie', '#4C6075', F_HOOD, path('M290 170C270 60 330 30 400 30S530 60 510 170Z', '#3B4A5A'))
bust('jersey', WHITE, F_JERSEY + line('M118 520L196 512', RED, 14) + line('M682 520L604 512', RED, 14))
bust('adinkra_tee', NIGHT, F_TEE, arms=ARMS.replace(INK, '#4A4766'))
bust('kaftan', '#2F7563', F_KAFTAN)
bust('denim_jacket', DENIM2, F_DENIM)
bust('blazer', BLUE, F_BLAZER)
SIDE = line('M176 210C150 300 144 460 138 640', INK, 30) + line('M176 210C150 300 144 460 138 640', CREAM, 16) + line('M624 210C650 300 656 460 662 640', INK, 30) + line('M624 210C650 300 656 460 662 640', CREAM, 16)
bust('tracksuit', RED, F_TRACK, arms=ARMS + SIDE)

# Kaba: a fitted blouse with puffed sleeves and a scooped neck
K_BODY = 'M286 164Q300 262 400 270Q500 262 514 164L580 186L566 420L590 660H210L234 420L220 186Z'
puff = lambda x, s: f'M{x} 168C{x - 70 * s} 130 {x - 164 * s} 190 {x - 158 * s} 300C{x - 150 * s} 372 {x - 60 * s} 380 {x - 8 * s} 344Z'
svg('body/kaba', 800, 640, neck(400), path(CHEST, SKIN), ARMS,
    clip('k', K_BODY, rings(200, 150, 400, 520)), clip('l', puff(256, 1), rings(90, 130, 200, 260)), clip('r', puff(544, -1), rings(520, 130, 200, 260)),
    line('M286 164Q300 262 400 270Q500 262 514 164', INK, 20), line('M286 164Q300 262 400 270Q500 262 514 164', GOLD, 8))
# Off-shoulder Ankara dress
RUFF = 'M140 250Q400 200 660 250L676 360Q640 384 610 356Q570 392 530 360Q490 394 450 362Q400 396 350 362Q310 394 270 360Q230 392 190 356Q160 384 124 360Z'
svg('body/ankara_dress', 800, 640, neck(400), path(CHEST, SKIN), path('M346 160Q370 182 390 184M454 160Q430 182 410 184', stroke=f'stroke="{INK}" stroke-width="7" {R}'), ARMS,
    clip('b', 'M216 340H584L566 480L590 660H210L234 480Z', fans(200, 330, 400, 340)), clip('r', RUFF, fans(110, 220, 580, 180)))

# ---- figures -----------------------------------------------------------------
def sneaker(x, y, s, c):
    return path(f'M{x - 40 * s} {y - 10}L{x - 36 * s} {y - 62}H{x + 24 * s}Q{x + 40 * s} {y - 42} {x + 82 * s} {y - 36}Q{x + 100 * s} {y - 28} {x + 98 * s} {y - 10}Z', c) + path(f'M{x - 44 * s} {y - 14}H{x + 102 * s}V{y}H{x - 44 * s}Z', SOLE) + line(f'M{x + 18 * s} {y - 46}L{x + 34 * s} {y - 30}', SOLE, 7)
flip = lambda d: re.sub(r'(-?\d+) (-?\d+)', lambda m: f'{1000 - int(m[1])} {m[2]}', d)
DOWN, HIP, POCKET = 'M350 208Q292 320 302 430Q304 520 322 596', 'M350 208Q236 330 250 400Q290 470 374 520', 'M350 208Q270 340 290 450Q310 560 376 610'
UP, PHONE = 'M350 208Q232 320 222 262Q214 190 236 96', 'M350 208Q262 360 290 430Q340 470 420 420'
def along(d, step=.05):
    """Points down the middle of an arm drawn with M, L and Q."""
    pts, at = [], None
    for k, a in re.findall(r'([MLQ])([^MLQ]*)', d):
        v = list(map(float, re.findall(r'-?[\d.]+', a)))
        for i in range(0, len(v), 4 if k == 'Q' else 2):
            if k == 'M': at = (v[0], v[1]); pts.append(at); continue
            to = (v[i + 2], v[i + 3]) if k == 'Q' else (v[i], v[i + 1])
            via = (v[i], v[i + 1]) if k == 'Q' else ((at[0] + to[0]) / 2, (at[1] + to[1]) / 2)
            for j in range(1, round(1 / step) + 1):
                t = j * step
                pts.append(tuple((1 - t) ** 2 * at[q] + 2 * t * (1 - t) * via[q] + t * t * to[q] for q in (0, 1)))
            at = to
    return pts
def sleeve(d, length=132, r=45, hem=53):
    """A short sleeve on the arm [d]: round over the shoulder, along the arm
    for [length], and flat at the hem, a little wider than the arm."""
    pts, run, mid = along(d), 0, []
    for p, q in zip(pts, pts[1:]):
        gone = math.dist(p, q)
        a = math.atan2(q[1] - p[1], q[0] - p[0])
        mid.append((*p, a, run))
        if run + gone >= length:
            k = (length - run) / gone
            mid.append((p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k, a, length))
            break
        run += gone
    side = lambda s: [(x - s * wide * math.sin(a), y + s * wide * math.cos(a)) for x, y, a, g in mid for wide in (r + (hem - r) * g / length,)]
    x, y, a, _ = mid[0]
    cap = [(x + r * math.cos(a + math.pi * (.5 + i / 8)), y + r * math.sin(a + math.pi * (.5 + i / 8))) for i in range(1, 8)]
    return 'M' + 'L'.join(f'{round(px)} {round(py)}' for px, py in side(1)[::-1] + cap + side(-1)) + 'Z'
def arm(d, c, short=None, w=56):
    """Long-sleeved with a hand, or bare with a [short] sleeve: CUFF for one
    that fits the arm, or a path of its own."""
    x, y = map(int, re.findall(r'(-?\d+) (-?\d+)$', d)[0])
    if short is None:
        # The hand carries on from the cuff, along the way the arm was going.
        px, py = map(int, re.findall(r'(-?\d+) (-?\d+)', d)[-2])
        q = math.hypot(x - px, y - py)
        return circ(x + 44 * (x - px) / q, y + 44 * (y - py) / q, 27, SKIN, L) + limb(d, w + 14, c)
    left = d.startswith('M3')
    if short == CUFF: short = sleeve(d)
    return limb(d, w, SKIN) + (path(short, c) if isinstance(c, str) else clip('sl' if left else 'sr', short, c(short)))
CUFF = 'fitted'
LEG, OUT = 'M434 640L424 1206', 'M566 640Q600 900 630 1202'
def legs(a, b, c, w=88): return limb(a, w, c) + limb(b, w, c) + path('M392 600H608V720L540 752H462L392 720Z', c, '')
def figure(name, *p, d='standing', h=1300): svg(f'pose/{d}/{name}', 1000, h, *p)
def top(f, front, b=700): return fill('t', PT(b), f) + shift(front)
KHAKI, BLACKISH = '#C9A66B', '#2B2B3A'

figure('ankara_shirt', legs(LEG, OUT, KHAKI), sandal(424, 1284, -1), sandal(630, 1284, 1), neck(500), arm(DOWN, area(diamonds), CUFF), top(area(diamonds), F_SHIRT), arm(flip(HIP), area(diamonds), CUFF))
figure('hoodie', path('M390 170C370 60 430 30 500 30S630 60 610 170Z', '#3B4A5A'), legs(LEG, OUT, BLACKISH, 94), sneaker(424, 1286, -1, WHITE), sneaker(630, 1286, 1, WHITE), neck(500), arm(flip(POCKET), '#4C6075'), top('#4C6075', F_HOOD),
       arm(PHONE, '#4C6075'), f'<rect x="404" y="344" width="52" height="92" rx="10" fill="{BLACKISH}" {L}/>')
shorts = limb('M434 650L428 860', 112, RED) + limb('M566 650L590 860', 112, RED) + path('M384 610H616V740H384Z', RED, '')
figure('jersey', limb('M428 840L424 1206', 70, SKIN), limb('M588 840L612 1202', 70, SKIN), limb('M425 1040L424 1206', 76, WHITE), limb('M603 1040L612 1202', 76, WHITE), shorts,
       sneaker(424, 1286, -1, GOLD), sneaker(612, 1286, 1, GOLD), neck(500), arm(DOWN, WHITE, CUFF), top(WHITE, F_JERSEY), arm(flip(HIP), WHITE, CUFF),
       circ(800, 1226, 60, WHITE, L), poly([(800 + 24 * a, 1226 + 24 * b) for a, b in ((0, -1), (.95, -.31), (.59, .81), (-.59, .81), (-.95, -.31))], NIGHT), *[line(d, INK, 6) for d in ('M800 1202V1168', 'M823 1219L856 1208', 'M777 1219L744 1208', 'M814 1246L834 1274', 'M786 1246L766 1274')])
figure('adinkra_tee', legs(LEG, OUT, DENIM2), sneaker(424, 1286, -1, RED), sneaker(630, 1286, 1, RED), neck(500), arm(UP, NIGHT, 'M372 146C330 160 276 220 244 268L300 342L384 270Z'), arm(flip(DOWN), NIGHT, CUFF), top(NIGHT, F_TEE), hand(236, 92, -1))
figure('kaftan', legs(LEG, 'M566 640L576 1206', '#245A4C'), sandal(424, 1284, -1), sandal(576, 1284, 1), neck(500), arm(DOWN, '#2F7563', w=70), arm(flip(DOWN), '#2F7563', w=70),
       path('M448 122C400 132 360 142 336 176L330 940H670L664 176C640 142 600 132 552 122Q500 190 448 122Z', '#2F7563'), line('M350 780L346 936', INK, 8), line('M650 780L654 936', INK, 8), shift(F_KAFTAN))
figure('denim_jacket', legs(LEG, OUT, BLACKISH, 80), sneaker(424, 1286, -1, '#E4572E'), sneaker(630, 1286, 1, '#E4572E'), neck(500), arm(POCKET, DENIM2), arm(flip(POCKET), DENIM2), top(DENIM2, F_DENIM, 660))
figure('blazer', legs(LEG, 'M566 640L576 1206', BLUE), shoe(424, 1280, -1), shoe(576, 1280, 1), neck(500), arm(DOWN, BLUE), top(BLUE, F_BLAZER, 730), arm(flip(POCKET), BLUE))
figure('tracksuit', legs('M440 640Q352 830 430 980Q450 1100 396 1200', 'M560 640Q716 800 640 960Q606 1080 680 1190', RED, 90), line('M404 660Q310 830 388 980', CREAM, 12), line('M600 660Q756 800 680 960', CREAM, 12),
       sneaker(396, 1286, -1, WHITE), sneaker(680, 1276, 1, WHITE), neck(500), arm(UP, RED), top(RED, F_TRACK, 680), arm('M650 208Q800 300 776 380Q730 440 640 420', RED))
SKIRT = 'M372 640H628C668 760 650 920 636 1010L700 1206Q500 1236 300 1206L364 1010C350 920 332 760 372 640Z'
figure('kaba', sandal(440, 1288, -1), sandal(560, 1288, 1), neck(500), path('M448 122C400 132 372 140 350 168L372 420H628L650 168C628 140 600 132 552 122Z', SKIN), limb('M338 300Q288 420 318 560', 52, SKIN), clip('s', SKIRT, rings(290, 620, 420, 620)),
       line('M590 1000L612 1210', INK, 8), clip('k', 'M404 160Q416 258 500 264Q584 258 596 160L646 176L626 470L690 700Q500 740 310 700L374 470L354 176Z', rings(300, 150, 400, 590)), limb('M662 300Q760 420 700 440Q660 500 622 520', 52, SKIN),
       clip('l', 'M372 164C310 130 250 190 254 282C262 344 330 350 376 316Z', rings(240, 130, 150, 230)), clip('r', 'M628 164C690 130 750 190 746 282C738 344 670 350 624 316Z', rings(620, 130, 150, 230)), line('M404 160Q416 258 500 264Q584 258 596 160', INK, 18), line('M404 160Q416 258 500 264Q584 258 596 160', GOLD, 7))
figure('ankara_dress', limb('M440 900L430 1206', 60, SKIN), limb('M560 900Q580 1060 606 1202', 60, SKIN), sandal(430, 1284, -1), sandal(606, 1284, 1), neck(500), path('M448 122C400 132 362 142 340 172L380 420H620L660 172C638 142 600 132 552 122Z', SKIN),
       limb(DOWN, 50, SKIN), clip('d', 'M372 300H628L612 500C650 680 720 820 740 950Q620 990 500 960Q380 990 260 950C280 820 350 680 388 500Z', fans(250, 290, 500, 700)), limb(flip(HIP), 50, SKIN),
       line('M388 500Q500 520 612 500', INK, 26), line('M388 500Q500 520 612 500', GOLD, 12), clip('r', 'M316 232Q500 196 684 232L694 330Q660 350 630 326Q600 354 564 330Q530 356 500 330Q466 356 436 330Q400 354 370 326Q340 350 306 330Z', fans(296, 210, 410, 160)))

# Seated: a kente cloth on a carved stool, and an everyday outfit in a wheelchair
STOOL = path('M240 700Q500 800 760 700L750 770Q500 850 250 770Z', '#9A6235') + path('M420 780H580V930H420Z', '#7F4E28') + path('M270 920H730V980H270Z', '#9A6235')
LAP = 'M338 318C420 316 504 250 540 122C600 134 642 146 664 178C716 240 730 420 724 560Q800 640 770 760C740 840 700 880 690 930Q500 970 310 930C300 880 260 840 230 760Q210 640 300 580C300 480 310 390 338 318Z'
figure('kente_seated', STOOL, sandal(400, 984, -1), sandal(600, 984, 1), neck(500), path('M448 122C400 132 360 142 336 176L338 420H664V176C640 142 600 132 552 122Q500 176 448 122Z', SKIN),
       clip('w', LAP, kente(150, -60, 750, 1150, 88, 100), 'rotate(-7 500 560)'), clip('o', 'M540 122C590 132 626 142 654 166C664 330 640 480 590 640C540 600 510 500 528 420C552 320 552 240 540 122Z', kente(380, 60, 420, 640, 88, 100), 'rotate(13 560 400)'),
       fold('M300 600Q400 690 470 660', 'M724 580Q640 690 540 670', 'M400 720Q390 840 400 930', 'M600 720Q620 840 600 930'), limb('M350 210Q290 340 290 440Q300 540 380 620', 54, SKIN), limb('M700 520L630 620', 54, SKIN), d='sitting', h=1000)
wheel = lambda x: f'<ellipse cx="{x}" cy="740" rx="36" ry="226" fill="none" stroke="{INK}" stroke-width="32"/><ellipse cx="{x}" cy="740" rx="36" ry="226" fill="none" stroke="#6C7A89" stroke-width="12"/>' + line(f'M{x} 520V960', '#6C7A89', 8)
figure('wheelchair', f'<rect x="300" y="330" width="400" height="380" rx="26" fill="{BLACKISH}" {L}/>', neck(500), path('M300 660H700V750H300Z', BLACKISH), top(area(diamonds), F_SHIRT, 680),
       limb('M430 670L392 720L404 900', 84, DENIM), limb('M570 670L608 720L596 900', 84, DENIM), sneaker(404, 972, -1, WHITE), sneaker(596, 972, 1, WHITE), line('M330 982H460', '#6C7A89', 18), line('M540 982H670', '#6C7A89', 18),
       wheel(244), wheel(756), arm('M350 208Q270 330 262 420Q262 500 280 560', area(diamonds), CUFF), arm('M650 208Q730 330 738 420Q738 500 720 560', area(diamonds), CUFF), d='sitting', h=1000)
