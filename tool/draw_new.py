"""Draws the fourth art set (and, by importing them, the first three). Run
draw_chair.py, which seats these outfits too:

    python tool/draw_chair.py .
"""
from draw_extra import *

PLUM, MAROON, SAND, OLIVE = '#7B2D5B', '#7A1F2B', '#E7D3A8', '#6B7A2E'

# ---- heads -------------------------------------------------------------------
def locs_(c, tips=GOLD):
    lk = lambda d: line(d, INK, 29) + line(d, c, 21) if c != INK else line(d, INK, 25)
    return (path('M300 104C190 104 150 190 164 320H436C450 190 410 104 300 104Z', c, '' if c == INK else L)
            + ''.join(lk(d) for d in ('M196 230Q150 330 186 470', 'M182 220Q108 330 146 520', 'M176 210Q80 320 104 480',
                                      'M404 230Q450 330 414 470', 'M418 220Q492 330 454 520', 'M424 210Q520 320 496 480'))
            + base + path('M184 290C162 168 222 110 300 110S438 168 416 290C410 250 392 224 372 210H228C208 224 190 250 184 290Z', c, '' if c == INK else L)
            + ''.join(lk(d) for d in ('M236 200L222 236', 'M272 196L266 226', 'M308 196L312 222', 'M344 196L354 228', 'M374 200L386 238'))
            + ''.join(line(d, tips, 9) for d in ('M126 428L150 424', 'M451 424L474 428', 'M98 470L118 470')))
head('grey_locs', locs_(GREY, CREAM))
head('blonde_fade', base, path(FADE, HONEY), *[line(d, '#8A5A17', 5) for d in ('M226 196Q300 168 374 196', 'M238 178Q300 152 362 178', 'M256 162Q300 144 344 162')])
head('frohawk', base, f'<path d="{FADE}" fill="{INK}" fill-opacity="0.45"/>', curls([(300, 70), (270, 96), (330, 96), (262, 140), (338, 140), (300, 118), (268, 182), (332, 182), (300, 166)], 30, INK))
TWIST = [(300 + r * math.cos(a), 236 - r * 0.92 * math.sin(a)) for r, k in ((150, 15), (108, 11), (62, 7)) for a in (math.pi * (i - .5) / (k - 2) for i in range(k))]
head('twist_out', ''.join(circ(x, y, 32, INK) for x, y in TWIST), base, path(CAP, INK, ''),
     *[line(f'M{x - 12:.0f} {y + 4:.0f}Q{x:.0f} {y - 12:.0f} {x + 12:.0f} {y + 2:.0f}', SKIN, 4, .35) for x, y in TWIST[::2]])
def beaded(x0, y0, x1, y1, c):
    return braid(x0, y0, x1, y1) + circ(x1, y1 + 14, 13, c, f'stroke="{INK}" stroke-width="5"')
head('knotless_braids', path('M300 112C200 112 156 190 162 320H438C444 190 400 112 300 112Z', INK, ''),
     *[beaded(x0, 240, x1, y1, c) for x0, x1, y1, c in ((196, 184, 540, GOLD), (176, 152, 566, CREAM), (160, 120, 540, GOLD), (404, 416, 540, GOLD), (424, 448, 566, CREAM), (440, 480, 540, GOLD))],
     base, path('M184 290C160 170 220 112 300 112S440 170 416 290C410 250 388 222 300 196C212 222 190 250 184 290Z', INK, ''), line('M300 194V118', SKIN, 6),
     *[line(d, SKIN, 5) for d in ('M262 205Q250 160 264 124', 'M226 222Q206 176 226 140', 'M338 205Q350 160 336 124', 'M374 222Q394 176 374 140')])
head('top_knot', circ(300, 104, 44, INK), base, f'<path d="{FADE}" fill="{INK}" fill-opacity="0.45"/>', path('M234 206Q240 150 300 140Q360 150 366 206Q300 190 234 206Z', INK, ''),
     line('M262 136Q300 154 338 136', INK, 16), shine('M276 100Q300 80 324 100', o=.4), shine('M262 192Q280 160 300 150', 'M338 192Q320 160 300 150', o=.35))
head('half_up', sides(INK, 150, 470), fluffy(300, 106, 62, 12, 22), base, path(CAP, INK, ''), line('M300 196V140', SKIN, 5), line('M256 146Q300 166 344 146', GOLD, 12), shine('M164 330V440', 'M436 330V440'))
head('pixie_cut', base, path('M184 300C168 170 230 120 310 118S440 176 416 292C410 252 396 230 380 220C330 236 270 230 232 198C214 228 198 256 184 300Z', INK, ''),
     shine('M250 160Q300 136 368 160', 'M232 196Q280 200 330 182', o=.4, w=5))
GELE = 'M150 236C100 150 150 40 250 40C270 0 340 0 360 40C470 40 510 150 452 236C440 220 400 214 300 210C200 214 160 220 150 236Z'
head('gele', base, clip('g', GELE, rings(80, -20, 460, 280, 62, '#0E7C66', GOLD, RED, CREAM)),
     *[line(d, INK, 8) for d in ('M300 210Q270 120 250 40', 'M300 210Q330 120 360 40', 'M300 210Q200 150 150 236', 'M300 210Q400 150 452 236', 'M300 210Q300 110 305 20')],
     path('M196 240Q300 200 404 240L398 262Q300 226 202 262Z', '#0E7C66'))
head('elder_scarf', base, path('M168 300C146 170 210 100 300 100S454 170 432 300C440 380 400 440 352 470L300 486L248 470C200 440 160 380 168 300ZM300 172C226 172 206 236 210 300C214 380 252 430 300 430S386 380 390 300C394 236 374 172 300 172Z', RED, L),
     path('M276 466Q300 448 324 466L340 530Q300 520 260 530Z', RED), path('M300 476L250 560L276 566L300 500L324 566L350 560Z', RED), line('M210 210Q300 160 390 210', '#8E1A1F', 7), line('M182 330Q186 400 236 448', '#8E1A1F', 7), line('M418 330Q414 400 364 448', '#8E1A1F', 7))
CROWN = 'M190 230L182 120L226 160L246 86L282 150L300 62L318 150L354 86L374 160L418 120L410 230Q300 196 190 230Z'
head('chief_crown', base, path(FADE, INK, ''), path(CROWN, GOLD), line('M192 212Q300 176 408 212', '#B8860B', 10),
     *[circ(x, y, 12, c, THIN) for x, y, c in ((246, 104, RED), (300, 82, GREEN), (354, 104, RED))], *[circ(x, 196, 7, '#B8860B') for x in (230, 266, 300, 334, 370)],
     line('M276 170Q300 150 324 170Q300 190 276 170', '#B8860B', 6))
head('kente_kufi', base, path(FADE, INK, ''), clip('k', 'M186 226L196 130Q300 92 404 130L414 226Q300 186 186 226Z', kente(170, 80, 260, 160, 44, 50)), line('M192 214Q300 176 408 214', NIGHT, 10))
head('white_turban', base, path(FADE, INK, ''), path('M178 236C150 120 220 66 300 66S450 120 422 236Q300 190 178 236Z', WHITE),
     *[line(d, SILVER, 7) for d in ('M186 200Q260 120 410 150', 'M192 170Q300 90 404 118', 'M200 226Q300 150 414 196', 'M230 96Q300 130 300 200')])
head('sports_headband', fluffy(300, 196, 136, 20, 28), base, path(CAP, INK, ''), line('M180 236Q300 170 420 236', INK, 48), line('M180 236Q300 170 420 236', WHITE, 34), line('M186 226Q300 162 414 226', RED, 9), line('M186 248Q300 184 414 248', RED, 9))
head('beret', base, path(FADE, INK, ''), path('M170 200C150 120 260 76 340 86C450 98 470 170 420 214Q300 176 170 200Z', RED), circ(318, 80, 10, RED, THIN), shine('M220 150Q300 110 380 130', c='#8E1A1F', o=1, w=6))
head('sun_hat', base, path('M210 196C214 110 260 82 300 82S386 110 390 196Z', SAND), path('M70 250Q300 140 530 250Q520 270 480 262Q300 220 120 262Q80 270 70 250Z', SAND), line('M212 190Q300 164 388 190', PINK, 20), circ(388, 184, 22, PINK, THIN), shine('M110 244Q300 180 490 244', c='#B9A57A', o=1, w=5))
head('silver_bob', path('M300 100C182 100 142 190 144 320L134 446Q186 470 230 440V300H370V440Q414 470 466 446L456 320C458 190 418 100 300 100Z', GREY, L), base,
     path('M182 306C164 168 222 114 300 114S436 168 418 306L402 246Q300 232 198 246Z', GREY), shine('M220 160Q300 112 372 152', 'M166 330V430', 'M434 330V430', c='#8F8A82', o=1, w=5))
head('red_twists', *[line(f'M{300 + 96 * math.cos(a):.0f} {216 - 70 * math.sin(a):.0f}L{300 + (150 + 12 * (i % 2)) * math.cos(a):.0f} {212 - (134 + 14 * (i % 2)) * math.sin(a):.0f}', INK, 27)
                     for i, a in enumerate(math.pi * (k - .3) / 12.4 for k in range(14))],
     *[circ(300 + (150 + 12 * (i % 2)) * math.cos(a), 212 - (134 + 14 * (i % 2)) * math.sin(a), 15, COPPER, f'stroke="{INK}" stroke-width="5"') for i, a in enumerate(math.pi * (k - .3) / 12.4 for k in range(14))],
     base, path(CAP, INK, ''), *[line(d, INK, 24) for d in ('M232 200L222 234', 'M264 196L262 226', 'M300 196V222', 'M336 196L338 226', 'M368 200L378 234')])
head('cornrow_fade', base, f'<path d="{FADE}" fill="{INK}" fill-opacity="0.45"/>', path('M226 214Q226 150 300 136Q374 150 374 214Q300 196 226 214Z', INK, ''),
     *[line(f'M{x} 210Q{x + (x - 300) * .1:.0f} 170 {300 + (x - 300) * .5:.0f} 138', SKIN, 5) for x in (252, 284, 316, 348)])
head('afro_part', fluffy(300, 212, 150, 22, 30), base, path(CAP, INK, ''), line('M250 210Q240 140 226 84', SKIN, 7))

# ---- faces -------------------------------------------------------------------
BLUSH = ''.join(f'<ellipse cx="{x}" cy="346" rx="26" ry="13" fill="{PINK}" fill-opacity="0.55"/>' for x in (226, 374))
face('shy', dot(252, 306, 11) + dot(352, 306, 11) + line('M230 272Q250 262 270 270', INK, 9) + line('M330 270Q350 262 370 272', INK, 9) + BLUSH, line('M282 394Q300 404 318 394'))
face('yawn', line('M230 300H270') + line('M330 300H370') + line('M228 264Q248 256 270 264', INK, 9) + line('M330 264Q352 256 372 264', INK, 9),
     f'<ellipse cx="300" cy="410" rx="30" ry="38" fill="{INK}"/>' + path('M282 432Q300 418 318 432Q312 446 300 446T282 432Z', '#E05A6B', ''))
spiral = lambda x: line(f'M{x} 296m-4 0a4 4 0 1 1 8 0a10 10 0 1 1 -18 0a16 16 0 1 1 30 0a22 22 0 1 1 -42 0', INK, 6)
face('dizzy', spiral(250) + spiral(350) + brows, line('M262 400Q276 388 290 400T318 400T340 396'))
face('pout', eyes + brows, path('M280 392Q300 380 320 392Q326 408 300 412Q274 408 280 392Z', '#C8414F', THIN))
face('raised_brow', eyes + line('M226 270Q248 262 272 268', INK, 9) + line('M330 244Q352 226 376 240', INK, 9), lip('M262 392Q300 400 340 384Q326 414 262 392Z') + line('M262 392Q310 404 340 384'))
face('grimace', line('M230 300L270 292') + line('M330 292L370 300') + line('M228 262L270 272', INK, 9) + line('M372 262L330 272', INK, 9),
     teeth('M248 382H352V416H248Z') + line('M248 399H352', INK, 6) + ''.join(line(f'M{x} 384V414', INK, 5) for x in (274, 300, 326)))
face('nervous_laugh', shut + brows + f'<path d="M408 222Q428 254 408 266Q388 254 408 222Z" fill="{SKY}" stroke="{INK}" stroke-width="5"/>', teeth('M252 382H348Q340 420 300 420T252 382Z'))
face('braces', eyes + brows, teeth('M248 380H352Q342 424 300 424T248 380Z') + line('M254 392H346', SILVER, 8) + ''.join(f'<rect x="{x - 6}" y="386" width="12" height="12" fill="{SILVER}" stroke="{INK}" stroke-width="3"/>' for x in (268, 290, 312, 334)))
face('beauty_mark', line('M230 294Q250 274 270 294') + dot(250, 298, 11) + line('M330 294Q350 274 370 294') + dot(350, 298, 11) + brows + dot(346, 372, 6),
     lip('M256 388Q280 372 300 380Q320 372 344 388Q300 434 256 388Z') + line('M256 388Q300 412 344 388'))
MARKS = ''.join(line(f'M{x} {y}L{x + d} {y + 22}', INK, 5) for x, d in ((212, 6), (226, 6), (240, 6), (388, -6), (374, -6), (360, -6)) for y in (330,))
face('face_marks', eyes + brows + MARKS, lip('M256 388Q280 372 300 380Q320 372 344 388Q300 434 256 388Z') + line('M256 388Q300 412 344 388'))
SPARK = lambda x, y: line(f'M{x} {y - 10}V{y + 10}M{x - 10} {y}H{x + 10}', SKIN, 4)
face('delighted', ''.join(circ(x, 294, 24, INK) + circ(x + 8, 286, 8, SKIN) + circ(x - 8, 302, 4, SKIN) for x in (250, 350)) + line('M226 254Q248 238 272 250', INK, 9) + line('M328 250Q352 238 374 254', INK, 9),
     path('M262 384H338Q332 424 300 424T262 384Z', INK) + path('M276 410Q300 398 324 410Q314 422 300 422T276 410Z', '#E05A6B', ''))
face('skeptical', dot(250, 296, 12) + line('M330 298H370') + line('M228 262L270 262', INK, 9) + line('M330 276L372 268', INK, 9), line('M270 400Q300 396 334 390'))

# ---- facial hair -------------------------------------------------------------
BOX = 'M192 320C196 420 240 468 300 468S404 420 408 320C396 352 376 360 350 358Q300 350 250 358C224 360 204 352 192 320ZM246 372H354Q346 432 300 432T246 372Z'
hair('boxed_beard', f'<path fill-rule="evenodd" d="{BOX}" fill="{INK}"/>', path(TASH, INK, ''), line('M210 356Q220 420 260 446', SKIN, 4, .3))
hair('mutton_chops', path('M186 280L212 284L222 380Q250 372 268 376Q256 392 230 400Q200 396 190 360Z', INK, ''), path('M414 280L388 284L378 380Q350 372 332 376Q344 392 370 400Q400 396 410 360Z', INK, ''), path(TASH, INK, ''))
hair('pencil_moustache', line('M258 372Q300 360 342 372', INK, 7))
hair('braided_beard', f'<path fill-rule="evenodd" d="{BEARD}" fill="{INK}"/>', path(TASH, INK, ''), *[f'<ellipse cx="300" cy="{y}" rx="16" ry="12" fill="{INK}" stroke="{SKIN}" stroke-opacity=".35" stroke-width="3"/>' for y in (470, 492, 514)], circ(300, 538, 12, GOLD, THIN))
hair('patchy_beard', *[f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{INK}" fill-opacity="0.45"/>' for x, y, rx, ry in ((212, 370, 16, 30), (388, 370, 16, 30), (300, 452, 34, 14), (248, 436, 14, 12), (352, 436, 14, 12))], line('M262 372Q300 362 338 372', INK, 9, .6))
hair('grey_goatee', path('M264 430Q300 420 336 430Q340 470 300 474Q260 470 264 430Z', GREY, THIN), path(TASH, GREY, THIN))
hair('imperial', path('M300 368Q272 356 246 368Q226 378 214 352Q218 386 250 384Q280 380 300 372Q320 380 350 384Q382 386 386 352Q374 378 354 368Q328 356 300 368Z', INK, ''), path('M290 428H310L304 470H296Z', INK, ''))
hair('horseshoe', path('M300 362Q264 352 244 372L238 450H254L262 382Q280 372 300 374Q320 372 338 382L346 450H362L356 372Q336 352 300 362Z', INK, ''))
hair('grey_stubble', f'<path fill-rule="evenodd" d="{BEARD}" fill="{GREY}" fill-opacity="0.35"/>' + ''.join(dot(x, y, 3) .replace(INK, '#9A958C') for x, y in ((214, 360), (230, 392), (252, 420), (282, 440), (318, 440), (348, 420), (370, 392), (386, 360), (300, 452), (266, 432), (334, 432))))
hair('sunnah_beard', f'<path fill-rule="evenodd" d="M188 320C190 450 240 520 300 520S410 450 412 320C400 350 384 362 360 380Q350 446 300 446T240 380C216 362 200 350 188 320Z" fill="{INK}"/>')

# ---- accessories -------------------------------------------------------------
TEAR = lambda x, s: f'M{x - 44 * s} 272Q{x} 264 {x + 44 * s} 272Q{x + 44 * s} 338 {x} 338Q{x - 44 * s} 330 {x - 44 * s} 272Z'
acc('aviators', *[path(TEAR(x, 1), '#7A6A4F" fill-opacity="0.7', f'stroke="{INK}" stroke-width="15" {R}') + path(TEAR(x, 1), 'none', f'stroke="{GOLD}" stroke-width="6" {R}') for x in (250, 350)], line('M290 276Q300 266 310 276', GOLD, 6), line('M206 280L186 276'), line('M394 280L414 276'))
HALF = lambda x: f'M{x - 40} 300H{x + 40}Q{x + 38} 334 {x} 334Q{x - 38} 334 {x - 40} 300Z'
acc('reading_chain', *[path(HALF(x), 'none', f'stroke="{INK}" stroke-width="14" {R}') + path(HALF(x), 'none', f'stroke="{RED}" stroke-width="6" {R}') for x in (250, 350)], line('M290 304Q300 296 310 304'),
    line('M210 304Q190 420 300 470Q410 420 390 304', GOLD, 4))
acc('monocle', circ(350, 296, 36, 'none', f'stroke="{INK}" stroke-width="15"'), circ(350, 296, 36, 'none', f'stroke="{GOLD}" stroke-width="6"'), line('M384 312Q420 420 380 480', GOLD, 4))
acc('nose_stud', circ(326, 344, 7, GOLD, f'stroke="{INK}" stroke-width="4"'))
acc('ear_cuffs', *[line(f'M{x} 288Q{x + d} 300 {x} 312', INK, 14) + line(f'M{x} 288Q{x + d} 300 {x} 312', GOLD, 6) for x, d in ((170, -16), (430, 16))], *[circ(x, 344, 7, GOLD, f'stroke="{INK}" stroke-width="4"') for x in (180, 420)])
acc('cross_necklace', line('M250 474Q256 536 300 540Q344 536 350 474', INK, 4), path('M292 536H308V552H322V566H308V594H292V566H278V552H292Z', GOLD, THIN))
acc('tasbih', *[circ(300 + 66 * math.sin(a), 480 + 72 * math.cos(a) - 72, 10, '#6B3E1F', f'stroke="{INK}" stroke-width="4"') for a in (math.pi * (i - 7) / 8.5 for i in range(15))], path('M292 556H308L314 594H286Z', '#6B3E1F', THIN))
acc('whistle', line('M256 474L294 540', RED, 9), line('M344 474L306 540', RED, 9), path('M276 540H330Q342 540 342 556V566H310V580Q290 584 276 566Z', SILVER, THIN), circ(296, 562, 6, INK))
acc('neck_tie', path('M282 468H318L326 492H274Z', RED, THIN), path('M286 492H314L328 600H272Z', RED, THIN), line('M282 520L320 540', '#8E1A1F', 5), line('M278 560L324 580', '#8E1A1F', 5))
acc('wool_scarf', path('M226 460Q300 520 374 460L392 508Q300 576 208 508Z', MAROON), path('M330 510L380 500L392 600H340Z', MAROON),
    *[line(d, GOLD, 9) for d in ('M218 486Q300 548 382 486', 'M344 540H386', 'M346 572H390')])
acc('adinkra_pendant', line('M246 474Q252 540 300 546Q348 540 354 474', '#6B3E1F', 6), circ(300, 566, 22, GOLD, THIN),
    line('M300 552Q288 560 292 572Q300 584 310 572Q314 560 300 552', '#8A6410', 5), line('M300 552V546', '#8A6410', 5))

# ---- outfits -----------------------------------------------------------------
def plaid(x0, y0, w, h, s=72, base='#B3261E', a='#1D1B2E', b='#F2B21B'):
    out = rect(x0, y0, w, h, base)
    for i in range(int(w / s) + 2): out += f'<rect x="{x0 + i * s}" y="{y0}" width="{s * .42:.0f}" height="{h}" fill="{a}" fill-opacity="0.35"/>' + rect(x0 + i * s + s * .7, y0, 4, h, b)
    for j in range(int(h / s) + 2): out += f'<rect x="{x0}" y="{y0 + j * s}" width="{w}" height="{s * .42:.0f}" fill="{a}" fill-opacity="0.35"/>' + rect(x0, y0 + j * s + s * .7, w, 4, b)
    return out
def tiedye(x0, y0, w, h, cx=400, cy=360):
    cols = ('#E84C88', '#F2B21B', '#1B8A8F', '#5B2A86', '#EE7B30')
    return rect(x0, y0, w, h, cols[0]) + ''.join(circ(cx, cy, r, cols[i % 5]) for i, r in reversed(list(enumerate(range(40, 900, 46)))))
outfit('plaid_shirt', area(plaid), CF + collar('#8E1A1F') + buttons((290, 380, 470, 560)), trousers=DENIM2, shoes=lambda x, s: sneaker(x, 1286, s, '#5A3A22'), R_=flip(POCKET), sleeve='#B3261E')
VEST = path('M330 132L400 300L470 132L560 170L540 654H260L240 170Z', '#2F6B4F') + ''.join(line(f'M{x} 150V654', '#24543E', 6) for x in (290, 510)) + line('M330 132L400 300L470 132', '#24543E', 14)
outfit('sweater_vest', WHITE, collar(WHITE) + VEST, trousers=KHAKI, shoes=sho, sleeve=WHITE, L_=POCKET)
outfit('tie_dye_tee', area(tiedye), band('#5B2A86', 8), short=True, trousers=DENIM2, shoes=snk(WHITE), R_=flip(HIP))
TIE = path('M390 200H410L418 232L400 470L382 232Z', '#B3261E', THIN) + path('M388 196H412L408 214H392Z', '#B3261E', THIN)
outfit('office_shirt', '#BFD8F2', collar(WHITE) + TIE + buttons((300, 400, 500, 600)), trousers=NIGHT, shoes=sho, L_=POCKET)
LAPELS = 'M344 124L316 220L346 232L336 270L400 482L352 250Z', 'M456 124L484 220L454 232L464 270L400 482L448 250Z'
KB = path('M350 126L400 196L450 126L440 430L400 480L360 430Z', WHITE, THIN) + ''.join(clip(f'p{i}', d, kente(280, 100, 240, 400, 40, 46)) for i, d in enumerate(LAPELS)) + line('M400 482V654', INK, 7) + buttons((530, 590), GOLD)
outfit('kente_blazer', NIGHT, KB, trousers=NIGHT, shoes=sho, R_=flip(POCKET))
BOILER = line('M400 160V654', INK, 8) + collar('#245C94') + path('M262 290H350V370H262Z', '#245C94', THIN) + path('M450 290H538V370H450Z', '#245C94', THIN) + f'<rect x="462" y="250" width="66" height="26" rx="6" fill="{WHITE}" {THIN}/>'
outfit('boiler_suit', '#2E6FB0', BOILER, trousers='#2E6FB0', shoes=lambda x, s: shoe(x, 1280, s), L_=HIP)
RAIN = line('M400 180V654', INK, 9) + ''.join(f'<rect x="{x}" y="{y}" width="34" height="14" rx="6" fill="{NIGHT}"/>' for x in (414,) for y in (260, 340, 420, 500)) + path('M300 130Q400 260 500 130', 'none', f'stroke="#E0A21A" stroke-width="20"')
outfit('rain_jacket', '#FFC42E', RAIN, behind=path('M290 170C270 60 330 26 400 26S530 60 510 170Z', '#E0A21A'), trousers=DENIM, shoes=lambda x, s: sneaker(x, 1286, s, '#2E6FB0'))
ZIPH = path('M356 130L380 140L380 654H420V140L444 130L452 654H348Z', WHITE) + line('M372 140V654', SILVER, 8) + line('M428 140V654', SILVER, 8) + band('#4A7349', 24) + line('M366 196L360 296', CREAM, 9) + line('M434 196L440 300', CREAM, 9)
outfit('zip_hoodie', '#5B8C5A', ZIPH, behind=path('M290 170C270 60 330 30 400 30S530 60 510 170Z', '#4A7349'), trousers=BLACKISH, shoes=snk(WHITE), R_=flip(POCKET))
RECORD = circ(400, 330, 70, NIGHT, f'stroke="{GOLD}" stroke-width="8"') + circ(400, 330, 46, 'none', f'stroke="{SILVER}" stroke-width="4"') + circ(400, 330, 20, RED) + circ(400, 330, 5, GOLD)
outfit('music_tee', BLACKISH, band(BLACKISH, 8) + RECORD, short=True, trousers=DENIM2, shoes=snk(RED), L_=POCKET)
WS = path('M350 126L400 196L450 126L440 430L400 480L360 430Z', NIGHT) + path(LAPELS[0], '#E8E2D6') + path(LAPELS[1], '#E8E2D6') + line('M400 482V654', INK, 7) + buttons((530, 590), '#E8E2D6') + path('M380 132L400 170L420 132Z', GOLD, THIN)
outfit('white_suit', WHITE, WS, trousers=WHITE, shoes=sho)
outfit('college_sweater', MAROON, band(MAROON, 24) + line('M200 440H600', CREAM, 18) + line('M200 474H600', GOLD, 10) + star(400, 330, 46, CREAM), trousers=KHAKI, shoes=snk(WHITE), R_=flip(POCKET))
outfit('ankara_blazer', area(rings, 82, '#0E7C66', GOLD, RED, CREAM), path('M350 126L400 196L450 126L440 430L400 480L360 430Z', NIGHT) + path(LAPELS[0], '#0B5E4D') + path(LAPELS[1], '#0B5E4D') + line('M400 482V654', INK, 7) + buttons((530, 590), GOLD), trousers=BLACKISH, shoes=sho, L_=POCKET, sleeve='#0E7C66')
SMOCK = lambda *a: fugu(*a).replace('#26345F', '#7A1F2B')
kaba('smock_kaba', tall(SMOCK), GOLD, SKIRT, 'M304 1200Q500 1230 696 1200')
vest('kente_slip', area(lambda *a: kente(*a, 70, 80)), line('M318 134Q400 290 482 134', NIGHT, 8), [limb('M440 900L430 1206', 60, SKIN), limb('M560 900Q580 1060 606 1202', 60, SKIN), sandal(430, 1284, -1), sandal(606, 1284, 1)], r=flip(HIP), over=True,
     cut='M404 134C406 220 384 290 356 306L384 520C350 680 280 820 260 960Q500 1010 740 960C720 820 650 680 616 520L644 306C616 290 594 220 596 134Q500 270 404 134Z')

NEW = {
    'head': ['grey_locs', 'blonde_fade', 'frohawk', 'twist_out', 'knotless_braids', 'top_knot', 'half_up', 'pixie_cut', 'gele', 'elder_scarf', 'chief_crown', 'kente_kufi', 'white_turban', 'sports_headband', 'beret', 'sun_hat', 'silver_bob', 'red_twists', 'cornrow_fade', 'afro_part'],
    'face': ['shy', 'yawn', 'dizzy', 'pout', 'raised_brow', 'grimace', 'nervous_laugh', 'braces', 'beauty_mark', 'face_marks', 'delighted', 'skeptical'],
    'facial-hair': ['boxed_beard', 'mutton_chops', 'pencil_moustache', 'braided_beard', 'patchy_beard', 'grey_goatee', 'imperial', 'horseshoe', 'grey_stubble', 'sunnah_beard'],
    'accessories': ['aviators', 'reading_chain', 'monocle', 'nose_stud', 'ear_cuffs', 'cross_necklace', 'tasbih', 'whistle', 'neck_tie', 'wool_scarf', 'adinkra_pendant'],
    'body': ['plaid_shirt', 'sweater_vest', 'tie_dye_tee', 'office_shirt', 'kente_blazer', 'boiler_suit', 'rain_jacket', 'zip_hoodie', 'music_tee', 'white_suit', 'college_sweater', 'ankara_blazer', 'smock_kaba', 'kente_slip'],
}

# A judge's robe: black, with the white collar and bands of Ghana's courts,
# and a gavel raised for order when standing.
ROBE = '#1B1A24'
FACINGS = line('M370 190L364 654', '#33313F', 22) + line('M430 190L436 654', '#33313F', 22)
BANDS = band(WHITE, 10) + path('M383 178H398V292H383Z', WHITE, THIN) + path('M402 178H417V292H402Z', WHITE, THIN)
JUDGE = CF + FACINGS + BANDS
bust('judge_robe', ROBE, JUDGE, arms=ARMS.replace(INK, '#4A4766'))
GAVEL = (line('M300 96L170 72', INK, 30) + line('M300 96L170 72', BROWN, 16)
         + f'<rect x="120" y="22" width="60" height="104" rx="14" transform="rotate(-10 150 74)" fill="{BROWN}" {L}/>'
         + line('M124 52L178 43', GOLD, 9) + line('M132 102L186 93', GOLD, 9))
figure('judge_robe', legs(LEG, 'M566 640L576 1206', BLACKISH), shoe(424, 1280, -1), shoe(576, 1280, 1), neck(500), arm(UP, ROBE, w=80), path(GOWN(230, 1090), ROBE), shift(JUDGE), arm(flip(DOWN), ROBE, w=80), GAVEL)
NEW['body'].append('judge_robe')

# Poses with something in hand. Each wears one outfit (`_wearing` in
# avatar_look.dart) and, like the robe, is never shuffled.
RAISED = 'M350 208Q232 320 222 262Q214 190 236 96'  # UP, hand about (246, 53)
LJ = (path('M350 126L400 196L450 126L462 654H392Z', WHITE, THIN) + path('M344 124L300 226L344 240L392 400L370 220Z', '#4A4659') + path('M456 124L500 226L456 240L424 360L432 220Z', '#4A4659')
      + line('M300 330L350 350', SILVER, 8) + line('M500 420L546 400', SILVER, 8))
BOMBER = band('#E84C88', 24) + line('M400 190V654', INK, 12) + line('M400 190V654', GOLD, 5)
JERSEY = band(GREEN, 12) + star(400, 300, 50) + line('M250 420H550', GREEN, 20) + line('M250 452H550', RED, 14)

# A selfie, phone up.
SELFIE = (f'<rect x="216" y="8" width="62" height="104" rx="12" transform="rotate(-8 247 60)" fill="{BLACKISH}" {L}/>'
          + f'<rect x="226" y="20" width="42" height="74" rx="6" transform="rotate(-8 247 60)" fill="#F6B9D0"/>'
          + circ(247, 101, 5, SILVER, f'transform="rotate(-8 247 60)"'))
figure('selfie', legs(LEG, OUT, BLACKISH), sneaker(424, 1286, -1, PINK), sneaker(630, 1286, 1, PINK), neck(500), arm(RAISED, '#E84C88'), top(area(fans), BOMBER), arm(flip(POCKET), '#E84C88'), SELFIE)

# Barber's clippers, held up.
CLIPPERS = (f'<rect x="222" y="22" width="50" height="104" rx="20" transform="rotate(-8 247 74)" fill="{SILVER}" {L}/>'
            + f'<rect x="218" y="10" width="58" height="20" rx="4" transform="rotate(-8 247 74)" fill="{INK}"/>'
            + line('M236 54L238 112', '#8C96A3', 6) + circ(250, 96, 6, RED))
figure('clippers', legs(LEG, OUT, DENIM2), sneaker(424, 1286, -1, '#33303F'), sneaker(630, 1286, 1, '#33303F'), neck(500), arm(RAISED, '#33303F'), top('#33303F', LJ, 660), arm(flip(POCKET), '#33303F'), CLIPPERS)

# A trotro mate's fan of cedi notes, folded long ways between the fingers.
def note(angle, c, pale):
    tf = f'transform="rotate({angle} 214 190)"'
    return f'<rect x="200" y="58" width="40" height="132" rx="6" fill="{c}" {L} {tf}/><rect x="208" y="70" width="24" height="108" rx="4" fill="none" stroke="{pale}" stroke-width="5" {tf}/>'
NOTES = ''.join(note(a, c, p) for a, c, p in ((-36, '#5B3F8C', '#B9A3DD'), (-16, '#2E6FB0', '#A9CDEE'), (4, '#3F8C4A', '#B4DDB9'), (24, '#B5522E', '#F0B9A2')))
figure('cedi_fan', legs(LEG, OUT, GREEN), sneaker(424, 1286, -1, WHITE), sneaker(630, 1286, 1, WHITE), neck(500), NOTES, arm('M350 208L266 340Q232 388 222 330L214 196', GOLD, CUFF), top(GOLD, JERSEY), arm(flip('M350 208L246 372Q226 408 254 436L350 536'), GOLD, CUFF))

# A phone with its screen cracked: Bra Kwame's excuse for everything.
CRACKED = (f'<rect x="404" y="344" width="52" height="92" rx="10" fill="{BLACKISH}" {L}/><rect x="412" y="354" width="36" height="70" rx="4" fill="#9FC3E6"/>'
           + ''.join(line(d, WHITE, 3) for d in ('M430 372L418 392L440 404L426 422', 'M430 372L446 366', 'M418 392L412 386', 'M440 404L448 412')))
figure('cracked_phone', path('M390 170C370 60 430 30 500 30S630 60 610 170Z', '#3B4A5A'), legs(LEG, OUT, BLACKISH, 94), sneaker(424, 1286, -1, WHITE), sneaker(630, 1286, 1, WHITE), neck(500), arm(flip(POCKET), '#4C6075'), top('#4C6075', F_HOOD), arm(PHONE, '#4C6075'), CRACKED)

# A teacher's pointer, aimed at the board.
POINT = 'M350 208Q250 250 170 244'
fn = tall(fans, 96)
figure('pointer', sandal(440, 1288, -1), sandal(560, 1288, 1), neck(500), SKIN_TOP, limb(POINT, 52, SKIN), circ(140, 242, 28, SKIN, L), line('M150 250L22 92', INK, 20), line('M150 250L22 92', BROWN, 9), circ(24, 94, 8, WHITE, THIN),
       fill('s', SKIRT, fn), line('M304 1200Q500 1230 696 1200', GOLD, 12), fill('k', 'M404 160Q416 258 500 264Q584 258 596 160L646 176L626 470L640 640Q500 680 360 640L374 470L354 176Z', fn), limb(flip(HIP), 52, SKIN),
       fill('l', 'M372 164C310 130 250 190 254 282C262 344 330 350 376 316Z', fn), fill('r', 'M628 164C690 130 750 190 746 282C738 344 670 350 624 316Z', fn), line('M404 160Q416 258 500 264Q584 258 596 160', INK, 18), line('M404 160Q416 258 500 264Q584 258 596 160', GOLD, 7))

# Modern dresses. No pose wears them: they stand under their own names.
BARE_TOP = path('M448 122C400 132 360 142 336 176L376 340H624L664 176C640 142 600 132 552 122Q500 176 448 122Z', SKIN)
DRESS_LEGS = limb('M440 700L430 1206', 60, SKIN) + limb('M560 700Q580 1000 606 1202', 60, SKIN)
SQUARE = 'M404 160Q416 258 500 264Q584 258 596 160'

# A satin slip dress, on thin straps.
SATIN, SHEEN = '#E84C88', '#F9A8C6'
STRAPS = lambda dx: ''.join(line(d, c, w) for d in (f'M{318 + dx} 214L{332 + dx} 134', f'M{482 + dx} 214L{468 + dx} 134') for c, w in ((INK, 20), (SATIN, 8)))
COWL = line('M344 252Q400 300 456 252', '#B32F66', 7) + line('M326 280Q400 362 474 280', '#B32F66', 7)
svg('body/slip_dress', 800, 640, neck(400), path(CHEST, SKIN), ARMS, STRAPS(0), path('M318 208Q356 242 400 246Q444 242 482 208Q500 306 586 346L594 660H206L214 346Q300 306 318 208Z', SATIN), COWL, line('M262 420Q250 520 262 610', SHEEN, 10))
SLIP = 'M418 208Q456 242 500 246Q544 242 582 208Q596 290 646 310L620 520Q656 660 670 900Q500 934 330 900Q344 660 380 520L354 310Q404 290 418 208Z'
figure('slip_dress', DRESS_LEGS, sandal(430, 1284, -1), sandal(606, 1284, 1), neck(500), BARE_TOP, limb(DOWN, 52, SKIN), STRAPS(100), path(SLIP, SATIN), shift(COWL), line('M404 600Q376 720 376 860', SHEEN, 10), line('M590 640Q612 740 616 850', '#B32F66', 7), limb(flip(HIP), 52, SKIN))

# A tennis dress: white, pleated, with a striped trim.
TENNIS = line('M318 134Q400 290 482 134', NIGHT, 12) + line('M400 216V330', INK, 6) + star(478, 330, 24, RED)
TENNIS_CUT = 'M404 134C406 220 384 290 356 306L380 530L306 800Q500 842 694 800L620 530L644 306C616 290 594 220 596 134Q500 270 404 134Z'
PLEATS = ''.join(line(f'M{x} 548L{500 + (x - 500) * 1.6:.0f} 806', INK, 6, .55) for x in (420, 460, 500, 540, 580))
TRIM = line('M380 534Q500 552 620 534', NIGHT, 16) + line('M318 778Q500 818 682 778', RED, 9)
vest('tennis_dress', WHITE, TENNIS, [DRESS_LEGS, sneaker(430, 1286, -1, WHITE), sneaker(606, 1286, 1, WHITE)], r=flip(HIP), over=True, cut=TENNIS_CUT)
figure('tennis_dress', DRESS_LEGS, sneaker(430, 1286, -1, WHITE), sneaker(606, 1286, 1, WHITE), neck(500), SKIN_TOP, limb(DOWN, 52, SKIN), path(TENNIS_CUT, WHITE), PLEATS, TRIM, shift(TENNIS), limb(flip(HIP), 52, SKIN))

# A denim pinafore over a striped tee.
TEE_STRIPES = area(lambda *a: stripes(*a, WHITE, NIGHT, 22))
PINAFORE = band(WHITE, 8) + F_DUNG
bust('denim_dress', TEE_STRIPES, PINAFORE, arms=ARMS)
PINA_SKIRT = 'M372 520H628L690 850Q500 888 310 850Z'
PINA_LINES = line('M500 540V866', '#3B6596', 7) + ''.join(circ(500, y, 9, GOLD, THIN) for y in (600, 680, 760)) + line('M324 826Q500 862 676 826', CREAM, 5) + line('M372 534H628', INK, 8)
figure('denim_dress', DRESS_LEGS, sneaker(430, 1286, -1, RED), sneaker(606, 1286, 1, RED), neck(500), arm(DOWN, TEE_STRIPES, CUFF), top(TEE_STRIPES, PINAFORE.replace('V654', 'V540'), 560), path(PINA_SKIRT, DENIM2), PINA_LINES, arm(flip(POCKET), TEE_STRIPES, CUFF))

# Lilac, with puffed sleeves and a tiered skirt.
LILAC, VIOLET = '#B9A3E3', '#7A5FB5'
svg('body/tiered_dress', 800, 640, neck(400), path(CHEST, SKIN), ARMS, path(K_BODY, LILAC), path(puff(256, 1), LILAC), path(puff(544, -1), LILAC), line('M286 164Q300 262 400 270Q500 262 514 164', INK, 20), line('M286 164Q300 262 400 270Q500 262 514 164', WHITE, 8), *[line(f'M{x} 330V600', VIOLET, 6, .6) for x in (340, 380, 420, 460)])
TIER1, TIER2 = 'M376 500H624L676 690Q500 724 324 690Z', 'M336 680H664L724 880Q500 922 276 880Z'
TIERS = path(TIER2, LILAC) + ''.join(line(f'M{x} 730L{500 + (x - 500) * 1.12:.0f} 800', VIOLET, 6, .7) for x in range(350, 660, 50)) + path(TIER1, LILAC) + ''.join(line(f'M{x} 520L{500 + (x - 500) * 1.15:.0f} 590', VIOLET, 6, .7) for x in range(400, 610, 40))
PUFFS = path('M372 164C310 130 250 190 254 282C262 344 330 350 376 316Z', LILAC) + path('M628 164C690 130 750 190 746 282C738 344 670 350 624 316Z', LILAC)
TIER_TOP = path(SQUARE + 'L646 176L624 460L626 516Q500 536 374 516L376 460L354 176Z', LILAC)
TIER_NECK = line(SQUARE, INK, 18) + line(SQUARE, WHITE, 7)
figure('tiered_dress', DRESS_LEGS, sneaker(430, 1286, -1, WHITE), sneaker(606, 1286, 1, WHITE), neck(500), SKIN_TOP, limb(DOWN, 52, SKIN), TIERS, TIER_TOP, limb(flip(HIP), 52, SKIN), PUFFS, TIER_NECK)
NEW['body'] += ['slip_dress', 'tennis_dress', 'denim_dress', 'tiered_dress']
