"""Draws the third art set (and, by importing them, the first two). Run from
the package root:

    python tool/draw_extra.py .
"""
from draw_more import *

PINK, TEAL, ORANGE, BROWN, LILAC, SKY = '#E86A92', '#1B8A8F', '#EE7B30', '#6B4226', '#9B7FD1', '#6FB7E0'
SILVER, THIN = '#C9CED6', f'stroke="{INK}" stroke-width="7" {R}'

# ---- heads -------------------------------------------------------------------
def sides(c, out=150, y=560):
    """Long straight hair falling either side of the neck."""
    return path(f'M300 100C180 100 {out - 4} 190 {out} 320L{out - 12} {y}Q{out + 40} {y + 18} 236 {y - 6}V300H364V{y - 6}Q{560 - out + 0} {y + 18} {612 - out} {y}L{600 - out} 320C{604 - out} 190 420 100 300 100Z', c)
shine = lambda *ds, c=SKIN, o=.3, w=4: ''.join(line(d, c, w, o) for d in ds)
COPPER = '#A8481F'
def big_afro(c): return ''.join(circ(300 + 150 * math.cos(a), 212 + 150 * math.sin(a), 38, INK) for a in (2 * math.pi * i / 22 for i in range(22))) + ''.join(circ(300 + 150 * math.cos(a), 212 + 150 * math.sin(a), 29, c) for a in (2 * math.pi * i / 22 for i in range(22))) + circ(300, 212, 152, c)
head('afro_comb', fluffy(300, 212, 150, 22, 30), line('M426 70L392 130', '#1D1B2E', 20), line('M426 70L392 130', GOLD, 10), path('M404 30L456 60L440 88L388 58Z', GOLD, THIN), base, path(CAP, INK, ''))
head('copper_afro', big_afro(COPPER), base, path(CAP, COPPER, ''), line('M184 290C190 250 204 226 224 214Q300 190 376 214C396 226 410 250 416 290', INK, 10))
head('mohawk', path('M248 190C230 110 250 40 300 24C350 40 370 110 352 190Z', INK), *[circ(x, y, 22, INK) for x, y in ((256, 130), (250, 90), (268, 54), (300, 36), (332, 54), (350, 90), (344, 130))], base,
     f'<path d="{FADE}" fill="{INK}" fill-opacity="0.45"/>', path('M244 216Q236 150 262 132H338Q364 150 356 216Q300 204 244 216Z', INK, ''))
head('side_part_fade', base, path(FADE, INK, ''), line('M232 212Q236 170 262 142', SKIN, 7), line('M196 236L226 230', SKIN, 5), shine('M280 186Q340 168 390 200', 'M290 166Q340 152 376 174'))
head('cornrows', *[braid(x, 230, e, f) for x, e, f in ((188, 176, 450), (412, 424, 450), (174, 146, 430), (426, 454, 430))], base, path(CAP, INK, ''),
     *[line(d, SKIN, 6) for d in ('M300 204V136', 'M268 206Q262 170 272 138', 'M332 206Q338 170 328 138', 'M236 214Q224 178 240 148', 'M364 214Q376 178 360 148', 'M208 234Q192 202 208 168', 'M392 234Q408 202 392 168')])
head('short_locs', *[line(d, INK, 27) for d in ('M210 180Q150 220 158 300', 'M220 150Q130 180 136 262', 'M390 180Q450 220 442 300', 'M380 150Q470 180 464 262', 'M250 130Q170 110 150 190', 'M350 130Q430 110 450 190')], base, path(CAP, INK, ''),
     *[line(d, INK, 25) for d in ('M238 190L214 250', 'M270 184L256 238', 'M302 182L304 236', 'M334 184L348 238', 'M364 190L388 250')], *[line(d, GOLD, 9) for d in ('M146 250L168 254', 'M432 254L454 250')])
head('loc_bun', *[loc(d) for d in ('M300 130Q230 110 232 60', 'M300 130Q260 80 290 30', 'M300 130Q340 80 316 26', 'M300 130Q370 110 372 60', 'M300 120Q240 60 260 40', 'M300 120Q360 60 346 40')], circ(300, 92, 46, INK), base, path(CAP, INK, ''),
     shine('M222 206Q250 160 290 138', 'M262 200Q276 168 296 138', 'M338 200Q324 168 304 138', 'M378 206Q350 160 310 138', o=.45, w=5), line('M256 130Q300 148 344 130', RED, 14))
head('space_buns', circ(196, 118, 50, INK), circ(404, 118, 50, INK), base, path(CAP, INK, ''), line('M300 202V136', SKIN, 6), *[line(d, SKIN, 5) for d in ('M262 206Q240 176 216 152', 'M338 206Q360 176 384 152', 'M222 224Q206 194 200 166', 'M378 224Q394 194 400 166')],
     shine('M172 112Q196 86 222 110', 'M378 110Q404 86 428 112', o=.4), line('M222 158L244 138', PINK, 12), line('M378 158L356 138', PINK, 12))
head('crown_braid', base, path(CAP, INK, ''), *[f'<ellipse cx="{n(300 + 116 * math.cos(a))}" cy="{n(232 - 98 * math.sin(a))}" rx="25" ry="17" transform="rotate({n(90 - math.degrees(a) + (28 if i % 2 else -28))} {n(300 + 116 * math.cos(a))} {n(232 - 98 * math.sin(a))})" fill="{INK}" stroke="{SKIN}" stroke-opacity="0.35" stroke-width="3"/>' for i, a in enumerate(math.pi * k / 14 for k in range(15))],
     *[circ(x, y, 8, GOLD) for x, y in ((232, 150), (300, 132), (368, 150))])
head('fulani_braids', *[braid(x, 240, e, f) for x, e, f in ((186, 170, 520), (172, 140, 500), (414, 430, 520), (428, 460, 500))], base, path(CAP, INK, ''), line('M300 226V136', SKIN, 5), line('M286 222V140', SKIN, 4), line('M314 222V140', SKIN, 4),
     *[line(d, SKIN, 5) for d in ('M252 208Q220 200 190 250', 'M256 178Q214 172 184 214', 'M348 208Q380 200 410 250', 'M344 178Q386 172 416 214')], *[circ(300, y, 8, c) for y, c in ((232, GOLD), (210, CREAM), (188, GOLD))], *[circ(x, y, 9, c, f'stroke="{INK}" stroke-width="4"') for x, y, c in ((196, 330, GOLD), (404, 330, GOLD), (184, 400, CREAM), (416, 400, CREAM))])
def dyed(x0, y0, x1, y1, c, k=13):
    s = ''
    for i in range(k):
        t = i / (k - 1); x = x0 + (x1 - x0) * (1 - (1 - t) ** 2); y = y0 + (y1 - y0) * t
        s += f'<ellipse cx="{n(x)}" cy="{n(y)}" rx="12" ry="17" fill="{INK if t < .35 else c}" stroke="{INK}" stroke-width="5"/>'
    return s
head('pink_braids', path('M300 112C200 112 156 190 162 320H438C444 190 400 112 300 112Z', INK, ''), *[dyed(*a, PINK) for a in ((196, 250, 182, 540), (176, 250, 152, 560), (162, 240, 122, 544), (404, 250, 418, 540), (424, 250, 448, 560), (438, 240, 478, 544))], base,
     path('M184 290C160 170 220 112 300 112S440 170 416 290C410 250 388 222 300 196C212 222 190 250 184 290Z', INK, ''), line('M300 194V118', SKIN, 6), *[line(d, SKIN, 5) for d in ('M262 205Q250 160 264 124', 'M226 222Q206 176 226 140', 'M338 205Q350 160 336 124', 'M374 222Q394 176 374 140')])
head('finger_waves', base, path('M182 306C166 176 226 124 300 124S434 176 418 306C406 290 412 262 396 246C372 250 352 226 330 222C290 232 262 206 236 226C214 236 204 262 182 306Z', INK, ''),
     shine('M206 226Q230 190 260 200T320 190T392 222', 'M212 196Q240 164 268 174T328 164T382 190', 'M236 166Q262 142 290 150T350 154', o=.45, w=5))
head('straight_long', sides(INK), base, path('M184 310C162 166 224 112 300 112S438 166 416 310C410 250 372 214 300 190C228 214 190 250 184 310Z', INK, ''), line('M300 188V120', SKIN, 5), shine('M164 330V520', 'M436 330V520', 'M190 330V500', 'M410 330V500'))
head('honey_long', sides(HONEY, 146, 540), base, path('M184 310C162 166 224 112 320 112S438 166 416 310C410 250 390 210 350 186C290 226 206 236 184 310Z', HONEY), shine('M164 330V500', 'M436 330V500', 'M220 200Q270 160 330 148', c='#8A5A17', o=1, w=5))
head('pink_bob', path('M300 100C182 100 142 190 144 320L134 430Q186 456 230 426V300H370V426Q414 456 466 430L456 320C458 190 418 100 300 100Z', PINK), base, path('M182 306C164 168 222 114 300 114S436 168 418 306L402 246Q300 232 198 246Z', PINK), shine('M220 160Q300 112 372 152', 'M166 330V420', 'M434 330V420', c='#A83A62', o=1, w=6))
head('curly_fringe', fluffy(300, 218, 136, 18, 32), base, path(CAP, INK, ''), *[circ(x, y, 20, INK) for x, y in ((206, 222), (236, 220), (268, 212), (300, 218), (332, 212), (364, 220), (394, 222))], *[line(f'M{x - 8} {y + 3}Q{x} {y - 10} {x + 9} {y + 2}', SKIN, 4, .35) for x, y in ((206, 222), (268, 212), (332, 212), (394, 222), (240, 180), (300, 180), (360, 190), (270, 130), (332, 130))])
head('puff_headband', fluffy(300, 118, 84, 15, 26), base, path(CAP, INK, ''), clip('b', 'M180 250C184 190 240 158 300 158S416 190 420 250L408 262Q390 204 300 200Q210 204 192 262Z', fans(170, 150, 260, 120, 60)))
head('kente_wrap', base, clip('w', 'M178 288C140 160 190 70 300 64S460 160 422 288C410 246 384 226 300 214C216 226 190 246 178 288Z', kente(120, 40, 380, 280, 60, 60), 'rotate(-18 300 180)'), clip('k', 'M300 214C250 190 236 130 270 92Q300 70 330 92C364 130 350 190 300 214Z', kente(200, 60, 220, 180, 48, 46), 'rotate(24 300 150)'), line('M196 230Q240 160 268 120', NIGHT, 7), line('M404 230Q360 160 332 120', NIGHT, 7))
head('satin_bonnet', base, path('M178 250C120 120 210 56 300 56S480 120 422 250Q300 190 178 250Z', LILAC), path('M176 232Q300 172 424 232V262Q300 204 176 262Z', '#7A5DB8'), shine('M220 190Q220 120 270 84', 'M300 176V84', 'M380 190Q380 120 330 84', c='#7A5DB8', o=1, w=6))
head('white_kufi', base, path(FADE, INK, ''), path('M186 226L196 130Q300 92 404 130L414 226Q300 186 186 226Z', CREAM), *[circ(200 + i * 25, 176 - 26 * math.sin(math.pi * i / 8) + (12 if i % 2 else 0), 5, '#B9A77E') for i in range(9)], line('M194 206Q300 168 406 206', '#B9A77E', 6), line('M200 146Q300 110 400 146', '#B9A77E', 6))
head('straw_hat', base, path('M206 206L222 104Q300 76 378 104L394 206Q300 180 206 206Z', '#E3BE74'), path('M100 236Q300 140 500 236Q300 232 100 236Z', '#E3BE74'), line('M209 190Q300 162 391 190', RED, 20), shine('M232 120Q300 100 368 120', 'M226 146Q300 124 374 146', 'M140 222Q300 160 460 222', c='#A57F36', o=1))
head('graduation_cap', base, path(FADE, INK, ''), path('M196 222V150H404V222Q300 182 196 222Z', NIGHT), path('M300 60L486 128L300 190L114 128Z', NIGHT), line('M300 126L452 142V214', GOLD, 8), path('M440 208H464L470 262H434Z', GOLD, THIN))
head('hard_hat', base, path('M190 222C180 120 240 78 300 78S420 120 410 222Q300 184 190 222Z', '#FFC42E'), path('M160 236Q300 168 440 236Q300 218 160 236Z', '#FFC42E'), path('M276 80H324V196H276Z', '#E0A21A', THIN))
head('chef_hat', base, path('M204 212V130C130 130 140 40 220 56C240 4 360 4 380 56C460 40 470 130 396 130V212Q300 176 204 212Z', WHITE), path('M200 216V174Q300 140 400 174V216Q300 180 200 216Z', WHITE), shine('M250 140V100', 'M300 132V84', 'M350 140V100', c=SILVER, o=1, w=7))
head('backwards_cap', base, path(FADE, INK, ''), path('M182 236C172 116 236 80 300 80S428 116 418 236Q300 192 182 236Z', BLUE), path('M256 212Q300 160 344 212Q300 198 256 212Z', SKIN), line('M256 214Q300 196 344 214', GOLD, 10), shine('M300 160V88', 'M230 208Q228 130 288 90', 'M370 208Q372 130 312 90', c=NIGHT, o=.7))
def hijab(c, d): return (f'<path fill-rule="evenodd" d="M300 108C186 108 148 210 160 330C166 420 116 480 132 566Q300 610 468 566C484 480 434 420 440 330C452 210 414 108 300 108ZM300 188C226 188 206 244 208 306C210 386 250 438 300 438S390 386 392 306C394 244 374 188 300 188Z" fill="{c}" {L}/>' + ''.join(line(q, d, 7) for q in ('M184 430Q290 520 440 500', 'M176 490Q290 560 420 560', 'M214 196Q250 152 304 148')))
head('teal_hijab', base, hijab(TEAL, '#0E5559')); head('cream_hijab', base, hijab('#E9DCC3', '#B7A37C'))
head('gold_updo', path('M232 160C210 60 250 14 300 14S390 60 368 160Z', INK), *[line(f'M{240 - k * 2} {y}Q300 {y - 22} {360 + k * 2} {y}', GOLD, 9) for k, y in enumerate((60, 90, 120))], circ(300, 24, 13, GOLD, THIN), base, path(CAP, INK, ''), line('M196 222Q300 156 404 222', GOLD, 9), *[circ(x, y, 13, GOLD, THIN) for x, y in ((218, 206), (258, 188), (300, 182), (342, 188), (382, 206))], *[line(f'M{x} {y}V{y + 22}', GOLD, 6) for x, y in ((258, 200), (300, 194), (342, 200))])
head('grey_balding', base, path('M186 300C172 250 180 214 208 196C212 220 206 250 200 286Z', GREY), path('M414 300C428 250 420 214 392 196C388 220 394 250 400 286Z', GREY), shine('M270 176Q300 166 330 176', c=WHITE, o=.4, w=8))
head('grey_afro', ''.join(circ(300 + 128 * math.cos(a), 214 + 120 * math.sin(a), 36, INK) for a in (2 * math.pi * i / 20 for i in range(20))) + ''.join(circ(300 + 128 * math.cos(a), 214 + 120 * math.sin(a), 27, GREY) for a in (2 * math.pi * i / 20 for i in range(20))) + circ(300, 214, 126, GREY), base, path(CAP, GREY, ''), line('M184 290C190 250 204 226 224 214Q300 190 376 214C396 226 410 250 416 290', INK, 10))
head('swim_afro_bun', fluffy(300, 92, 60, 12, 22), base, path(CAP, INK, ''), shine('M222 206Q250 164 290 144', 'M378 206Q350 164 310 144', 'M300 198V146', o=.4), line('M252 142Q300 164 348 142', TEAL, 16))

# ---- faces -------------------------------------------------------------------
SMILE = lip('M256 388Q280 372 300 380Q320 372 344 388Q300 434 256 388Z') + line('M256 388Q300 412 344 388')
GRIN = teeth('M248 380H352Q342 424 300 424T248 380Z')
whites = lambda dx: ''.join(circ(x, 296, 20, SKIN, THIN) + dot(x + dx, 296, 9) for x in (250, 350))
face('side_eye', whites(9) + line('M226 262L274 264') + line('M326 264L374 262'), line('M270 398Q300 390 332 400'))
DROP = lambda x, y: f'<path d="M{x} {y}Q{x + 16} {y + 28} {x} {y + 34}Q{x - 16} {y + 28} {x} {y}Z" fill="{SKY}" stroke="{INK}" stroke-width="5"/>'
face('crying', shut.replace('282', '310') + line('M228 268L264 252', INK, 9) + line('M372 268L336 252', INK, 9) + DROP(240, 314) + DROP(360, 314), path('M262 412Q300 370 338 412Q300 424 262 412Z', INK))
face('joy_tears', shut + brows + DROP(218, 296) + DROP(382, 296), teeth('M246 378H354Q346 434 300 434T246 378Z'))
heart = lambda x, y, s, c: f'<path d="M{x} {y + s}C{x - 1.5 * s:.0f} {y} {x - .8 * s:.0f} {y - s} {x} {y - .35 * s:.0f}C{x + .8 * s:.0f} {y - s} {x + 1.5 * s:.0f} {y} {x} {y + s}Z" fill="{c}" {THIN}/>'
face('heart_eyes', heart(250, 294, 24, RED) + heart(350, 294, 24, RED) + brows, GRIN)
face('star_eyes', star(250, 296, 28, INK) + star(250, 296, 18, GOLD) + star(350, 296, 28, INK) + star(350, 296, 18, GOLD) + line('M226 252Q250 238 274 252', INK, 9) + line('M326 252Q350 238 374 252', INK, 9), GRIN)
face('sleepy', line('M230 298H270') + line('M330 298H370') + line('M236 310H264', INK, 5, .4) + line('M336 310H364', INK, 5, .4) + line('M228 270Q248 264 270 270', INK, 9) + line('M330 270Q352 264 372 270', INK, 9), f'<ellipse cx="304" cy="400" rx="14" ry="11" fill="{INK}"/>')
face('gap_tooth', eyes + brows, GRIN + path('M294 382H306V398H294Z', INK, ''))
face('gold_tooth', eyes + brows, GRIN + path('M312 382H332V400H312Z', GOLD, f'stroke="{INK}" stroke-width="4"'))
face('dimples', eyes + brows, SMILE + line('M236 376Q228 388 236 400', INK, 6) + line('M364 376Q372 388 364 400', INK, 6))
face('freckles', eyes + brows + ''.join(circ(x, y, 4, INK, 'fill-opacity="0.45"') for x, y in ((226, 330), (242, 340), (256, 328), (232, 350), (374, 330), (358, 340), (344, 328), (368, 350))), SMILE)
face('bored', ''.join(circ(x, 298, 12, INK) + line(f'M{x - 22} 288H{x + 22}') for x in (250, 350)) + line('M228 264H270', INK, 9) + line('M330 264H372', INK, 9), line('M270 400H330'))
face('whistling', eyes + line('M226 256Q248 242 270 254', INK, 9) + line('M330 254Q352 242 374 256', INK, 9), circ(306, 398, 14, INK) + line('M286 388Q280 398 286 408', INK, 6) + line('M378 372V338L402 332V364', INK, 6) + circ(371, 373, 9, INK) + circ(395, 365, 9, INK))
face('big_laugh', line('M228 284L264 298L228 312') + line('M372 284L336 298L372 312') + brows, path('M240 372H360Q354 440 300 440T240 372Z', INK) + path('M254 378H346L340 392H260Z', SKIN, '') + path('M268 424Q300 404 332 424Q318 436 300 436T268 424Z', '#E05A6B', ''))
face('plum_lips', line('M230 296Q250 276 270 296') + dot(250, 299, 10) + line('M330 296Q350 276 370 296') + dot(350, 299, 10) + LASH + brows, path('M258 390Q280 374 300 383Q320 374 342 390Q300 430 258 390Z', '#5E1742', THIN) + line('M264 391Q300 406 336 391', INK, 6))
face('worried', eyes + line('M230 264L266 252', INK, 9) + line('M370 264L334 252', INK, 9) + DROP(402, 226), line('M262 402Q274 390 286 402T310 402T336 402'))
face('determined', eyes + line('M228 262L272 270') + line('M372 262L328 270'), line('M268 394Q300 402 332 394') + line('M284 414H316', INK, 6, .4))

# ---- facial hair -------------------------------------------------------------
hair('chin_strap', f'<path fill-rule="evenodd" d="M188 320C194 410 240 464 300 464S406 410 412 320L394 324C386 400 350 438 300 438S214 400 206 324Z" fill="{INK}"/>')
hair('long_beard', f'<path fill-rule="evenodd" d="M188 330C186 450 240 548 300 560C360 548 414 450 412 330C398 362 376 366 350 362Q300 352 250 362C224 366 202 362 188 330ZM244 372H356Q346 436 300 436T244 372Z" fill="{INK}"/>', shine('M270 460Q276 510 292 536', 'M330 460Q324 510 308 536', 'M300 456V540'))
hair('soul_patch', path('M286 428H314L306 452H294Z', INK, THIN))
hair('sideburns', path('M186 280L210 284L214 372Q196 360 188 330Z', INK, ''), path('M414 280L390 284L386 372Q404 360 412 330Z', INK, ''))
hair('grey_moustache', path('M232 382Q264 348 300 362Q336 348 368 382Q334 390 300 376Q266 390 232 382Z', GREY, THIN))
hair('handlebar', path('M300 364Q270 350 246 374Q232 388 222 366Q220 396 250 394Q280 390 300 374Q320 390 350 394Q380 396 378 366Q368 388 354 374Q330 350 300 364Z', INK, ''))

# ---- accessories -------------------------------------------------------------
def frames(d1, d2, c, f='none', w=8): return ''.join(f'<path d="{d}" fill="{f}" stroke="{k}" stroke-width="{q}" {R}/>' for d in (d1, d2) for k, q in ((INK, w + 9), (c, w))) + line('M290 288Q300 280 310 288') + line('M206 286L186 280') + line('M394 286L414 280')
acc('cat_eye_glasses', frames('M200 266Q250 262 290 278Q292 330 250 332Q212 330 200 266Z', 'M400 266Q350 262 310 278Q308 330 350 332Q388 330 400 266Z', RED))
disc = lambda x: f'M{x - 40} 296A40 40 0 1 1 {x + 40} 296A40 40 0 1 1 {x - 40} 296Z'
acc('round_sunglasses', frames(disc(250), disc(350), GOLD, '#5A3A6E', 6))
acc('heart_sunglasses', *[heart(x, 296, 40, PINK) for x in (248, 352)], line('M288 284H312'), line('M206 280L186 276'), line('M394 280L414 276'))
acc('eyepatch', line('M188 238L330 280', INK, 9), line('M388 268L414 256', INK, 9), path('M316 270Q350 258 386 270Q388 330 350 334Q314 330 316 270Z', NIGHT))
acc('earbuds', *[circ(x, 318, 12, WHITE, THIN) + line(f'M{x} 324V356', INK, 18) + line(f'M{x} 324V354', WHITE, 8) for x in (186, 414)])
acc('nose_ring', circ(326, 350, 11, 'none', f'stroke="{INK}" stroke-width="10"'), circ(326, 350, 11, 'none', f'stroke="{GOLD}" stroke-width="5"'))
acc('beaded_earrings', *[circ(x, 350 + k * 22, 12, c, f'stroke="{INK}" stroke-width="5"') for x in (176, 424) for k, c in enumerate((GOLD, RED, '#2463B0', GREEN))])
acc('gold_collar', *[line(f'M{248 - k * 8} {470 + k * 8}Q300 {540 + k * 26} {352 + k * 8} {470 + k * 8}', c, w) for k in range(3) for c, w in ((INK, 24), (GOLD, 13))], circ(300, 566, 15, GOLD, THIN), circ(300, 566, 6, RED))
KB = lambda pts: ''.join(poly([(x - 18, y - 12), (x + 18, y - 12), (x + 18, y + 12), (x - 18, y + 12)], c) for x, y, c in pts)
acc('kente_scarf', path('M238 470Q300 530 362 470L374 506Q300 572 226 506Z', GOLD), *[line(f'M{300 + a} {512 - abs(a) * .28:.0f}L{300 + a * 1.1:.0f} {540 - abs(a) * .3:.0f}', c, 11) for a, c in ((-58, GREEN), (-34, RED), (-10, NIGHT), (14, GREEN), (38, RED), (60, NIGHT))], path('M330 520L384 512L396 598H340Z', GOLD), *[line(f'M{338 + k} {536 + k * 18}L{388 + k * 2} {532 + k * 18}', c, 9) for k, c in enumerate((RED, GREEN, NIGHT))])
acc('neck_headphones', line('M236 470Q240 560 300 566Q360 560 364 470', INK, 30), line('M236 470Q240 560 300 566Q360 560 364 470', TEAL, 14), *[f'<rect x="{x}" y="448" width="40" height="70" rx="18" fill="{TEAL}" {L}/>' for x in (206, 354)])
acc('face_mask', path('M206 346Q300 316 394 346L386 406Q360 452 300 456Q240 452 214 406Z', SKY), line('M206 350L184 316', INK, 6), line('M394 350L416 316', INK, 6), shine('M222 374Q300 350 378 374', 'M226 400Q300 380 374 400', c='#3B86B2', o=1, w=5))
acc('ear_flower', *[circ(420 + 25 * math.cos(a), 250 + 25 * math.sin(a), 20, RED, THIN) for a in (2 * math.pi * i / 5 - .3 for i in range(5))], circ(420, 250, 13, GOLD, f'stroke="{INK}" stroke-width="5"'))
acc('medal', line('M256 474L296 552', INK, 26), line('M344 474L304 552', INK, 26), line('M256 474L296 552', RED, 13), line('M344 474L304 552', GREEN, 13), circ(300, 570, 24, GOLD, THIN), star(300, 571, 15))
acc('bow_tie', path('M300 496L246 470V526Z', RED), path('M300 496L354 470V526Z', RED), circ(300, 497, 13, RED, THIN))
acc('pearls', *[circ(300 + 60 * math.sin(a), 474 + 50 * math.cos(a), 11, WHITE, f'stroke="{INK}" stroke-width="5"') for a in (math.pi * (i - 5) / 10.5 for i in range(11))])
acc('cowrie_choker', line('M248 468Q300 502 352 468', '#6B4226', 14), *[f'<ellipse cx="{x}" cy="{y}" rx="10" ry="14" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>' + line(f'M{x} {y - 6}V{y + 6}', INK, 4) for x, y in ((258, 474), (279, 483), (300, 486), (321, 483), (342, 474))])
acc('plaster', f'<rect x="216" y="326" width="56" height="24" rx="11" transform="rotate(-18 244 338)" fill="#E7B98B" {THIN}/>', circ(238, 340, 3, INK), circ(250, 336, 3, INK))
acc('lanyard', line('M254 474L296 560', INK, 18), line('M346 474L304 560', INK, 18), line('M254 474L296 560', BLUE, 9), line('M346 474L304 560', BLUE, 9), f'<rect x="272" y="552" width="56" height="46" rx="6" fill="{WHITE}" {THIN}/>')

# ---- clothes -----------------------------------------------------------------
def stripes(x0, y0, w, h, a, b, s=48): return rect(x0, y0, w, h, a) + ''.join(rect(x0, y0 + 60 + i * s * 2, w, s, b) for i in range(int(h / s / 2) + 1))
def batik(x0, y0, w, h, s=110, base='#2B4C9B', a='#7FB2E5', b='#CFE4F7'):
    out = rect(x0, y0, w, h, base)
    for i, (x, y) in enumerate(grid(x0, y0, w, h, s)):
        out += circ(x, y, s * .36, a) + circ(x, y, s * .25, base) + circ(x, y, s * .14, b) + circ(x + s * .5, y + s * .1, s * .07, b)
    return out
def weave(x0, y0, w, h): return kente(x0, y0, w, h, 70, 80)
WORN = {}  # What draw_chair.py needs to seat each outfit.
def outfit(name, f, front, behind='', arms=ARMS, trousers=BLACKISH, shoes=None, short=False, pose=None, b=700, L_=DOWN, R_=None, inframe='', sleeve=None):
    """Draws one outfit as a bust and as a standing figure."""
    WORN[name] = dict(f=f, front=front, trousers=trousers, shoes=shoes, short=short, sleeve=sleeve)
    bust(name, f, front, behind, arms)
    R_ = R_ or flip(DOWN)
    cuff = (CUFF, CUFF) if short else (None, None)
    foot = shoes or (lambda x, s: sneaker(x, 1286, s, WHITE))
    a1, a2 = arm(L_, sleeve or f, cuff[0]), arm(R_, sleeve or f, cuff[1])
    over = lambda d: d in (HIP, PHONE, flip(HIP), flip(PHONE))
    figure(name, shift(behind) if behind else '', legs(LEG, OUT, trousers), foot(424, -1), foot(630, 1), neck(500), '' if over(L_) else a1, '' if over(R_) else a2, top(f, front, b), a1 if over(L_) else '', a2 if over(R_) else '', inframe)
snk = lambda c: (lambda x, s: sneaker(x, 1286, s, c)); sho = lambda x, s: shoe(x, 1280, s); sdl = lambda x, s: sandal(x, 1284, s)

polo = lambda c: path('M384 190H416V290H384Z', c, THIN) + collar(c) + circ(400, 250, 6, CREAM, f'stroke="{INK}" stroke-width="4"')
outfit('polo', TEAL, polo('#146A6E'), short=True, trousers=KHAKI, shoes=snk(CREAM), R_=flip(POCKET))
outfit('striped_tee', area(stripes, WHITE, RED), band(RED, 10), short=True, trousers=DENIM2, shoes=snk(RED), L_=HIP)
outfit('batik_shirt', area(batik), CF + collar('#CFE4F7') + buttons((290, 380, 470, 560)), short=True, trousers=WHITE, shoes=sdl, R_=flip(HIP))
outfit('kente_shirt', area(lambda *a: weave(*a)), CF + collar(NIGHT) + buttons((290, 380, 470, 560), GOLD), short=True, trousers=BLACKISH, shoes=sho)
outfit('kente_pocket_tee', WHITE, band(WHITE, 8) + path('M450 290H540V380L495 398L450 380Z', GOLD, THIN) + ''.join(line(f'M{455} {y}H{535}', c, 10) for y, c in ((306, RED), (328, GREEN), (350, NIGHT), (370, RED))), short=True, trousers=DENIM2, shoes=snk(GREEN), L_=POCKET)
F_DUNG = path('M312 320H488V654H312Z', DENIM2) + line('M346 134L336 330', INK, 36) + line('M346 134L336 330', DENIM2, 22) + line('M454 134L464 330', INK, 36) + line('M454 134L464 330', DENIM2, 22) + circ(336, 336, 10, GOLD, THIN) + circ(464, 336, 10, GOLD, THIN) + path('M352 400H448V470H352Z', '#3B6596', THIN)
outfit('dungarees', ORANGE, band(ORANGE, 8) + F_DUNG, short=True, trousers=DENIM2, shoes=snk(WHITE), b=660)
outfit('school_uniform', '#F3DE8A', CF + collar('#F3DE8A') + buttons((290, 380, 470, 560), BROWN) + path('M452 290H524V366H452Z', '#F3DE8A', THIN), short=True, trousers=BROWN, shoes=lambda x, s: sandal(x, 1284, s))
F_SCRUB = path('M350 126L400 236L450 126', SKIN) + line('M350 126L400 236L450 126', INK, 24) + line('M350 126L400 236L450 126', '#8ED3C7', 10) + path('M450 320H530V400H450Z', '#4FB3A4', THIN)
outfit('nurse_scrubs', '#4FB3A4', F_SCRUB, short=True, trousers='#4FB3A4', shoes=snk(WHITE), L_=POCKET)
STETH = line('M352 130Q330 260 370 320T400 400', INK, 14) + line('M448 130Q470 260 430 320T400 400', INK, 14) + circ(400, 412, 17, SILVER, THIN)
outfit('doctor_coat', WHITE, path('M352 128L400 210L448 128L440 654H360Z', SKY, THIN) + path('M346 126L326 230L372 330L360 170Z', WHITE) + path('M454 126L474 230L428 330L440 170Z', WHITE) + STETH + path('M470 440H548V510H470Z', WHITE, THIN), trousers=BLUE, shoes=sho, b=820, R_=flip(POCKET))
outfit('chef_whites', WHITE, band(WHITE, 24) + line('M372 200V654', INK, 7) + ''.join(circ(x, y, 8, NIGHT) for x in (346, 430) for y in (260, 340, 420, 500)), trousers=BLACKISH, shoes=sho, L_=HIP)
APRON = band(PINK, 8) + path('M326 260H474L500 654H300Z', GREEN) + line('M344 134L336 262', GREEN, 14) + line('M456 134L464 262', GREEN, 14) + path('M340 440H460V540H340Z', GOLD, THIN) + line('M400 440V540', INK, 6)
outfit('market_apron', PINK, APRON, short=True, trousers=BROWN, shoes=sdl, R_=flip(HIP))
outfit('hi_vis', BLUE, path('M340 128L400 260L460 128L540 150V654H260V150Z', '#F7941D') + line('M400 260V654', INK, 7) + ''.join(line(d, c, w) for d in ('M264 430H536', 'M264 540H536', 'M306 146V424', 'M494 146V424') for c, w in ((INK, 30), ('#E9F25A', 18))), trousers=BLUE, shoes=lambda x, s: sneaker(x, 1286, s, '#B9794A'))
STOLE = ''.join(path(f'M{a} 128L{b} 128L{c} 560L{(c + d) // 2} 590L{d} 560Z', GOLD) + ''.join(line(f'M{min(c, d) + 8} {y}H{max(c, d) - 8}', k, 13) for y, k in zip(range(300, 560, 30), (RED, GREEN, NIGHT) * 3)) for a, b, c, d in ((332, 362, 372, 300), (468, 438, 428, 500)))
bust('graduation_gown', '#23213A', band(WHITE, 8) + CF + STOLE, arms=ARMS.replace(INK, '#4A4766'))
GOWN = lambda w, y: f'M448 122C400 132 360 142 336 176L{500 - w} {y}Q500 {y + 34} {500 + w} {y}L664 176C640 142 600 132 552 122Q500 190 448 122Z'
figure('graduation_gown', legs(LEG, 'M566 640L576 1206', BLACKISH), shoe(424, 1280, -1), shoe(576, 1280, 1), neck(500), arm(UP, '#23213A', w=80), path(GOWN(230, 1090), '#23213A'), shift(STOLE), arm(flip(DOWN), '#23213A', w=80),
       f'<rect x="168" y="36" width="130" height="34" rx="10" transform="rotate(-16 233 53)" fill="{CREAM}" {L}/>', line('M228 36L240 72', RED, 12))
outfit('ankara_bomber', area(fans), band('#E84C88', 24) + line('M400 190V654', INK, 12) + line('M400 190V654', GOLD, 5), trousers=BLACKISH, shoes=snk(PINK), R_=flip(POCKET), sleeve='#E84C88')
QUILT = ''.join(line(f'M130 {y}Q400 {y + 36} 670 {y}', INK, 7, .6) for y in range(260, 650, 78))
bust('puffer_jacket', ORANGE, QUILT + band(ORANGE, 34) + line('M400 200V654', INK, 9))
QF = ''.join(line(f'M{344} {y}Q500 {y + 26} {656} {y}', INK, 7, .6) for y in range(260, 690, 78))
figure('puffer_jacket', legs(LEG, OUT, DENIM), sneaker(424, 1286, -1, WHITE), sneaker(630, 1286, 1, WHITE), neck(500), arm(DOWN, ORANGE, w=82), arm(flip(POCKET), ORANGE, w=82), path(PT(680), ORANGE), QF, shift(band(ORANGE, 34) + line('M400 200V654', INK, 9)))
outfit('leather_jacket', '#33303F', path('M350 126L400 196L450 126L462 654H392Z', WHITE, THIN) + path('M344 124L300 226L344 240L392 400L370 220Z', '#4A4659') + path('M456 124L500 226L456 240L424 360L432 220Z', '#4A4659') + line('M300 330L350 350', SILVER, 8) + line('M500 420L546 400', SILVER, 8), trousers=DENIM2, shoes=lambda x, s: sneaker(x, 1286, s, '#33303F'), L_=POCKET, R_=flip(POCKET), b=660)
outfit('cardigan', '#B5446E', path('M350 126L400 400L450 126L400 190Z', WHITE, THIN) + line('M346 126L400 410L454 126', INK, 24) + line('M346 126L400 410L454 126', '#D9779A', 12) + line('M400 410V654', INK, 7) + buttons((470, 540, 610)), trousers=CREAM, shoes=sho, R_=flip(HIP))
outfit('turtleneck', BROWN, path('M346 84H454L462 166Q400 190 338 166Z', BROWN) + line('M350 126Q400 142 450 126', INK, 6), trousers=KHAKI, shoes=sho, L_=POCKET)
outfit('jalabiya', WHITE, band(GOLD, 8) + line('M400 190V420', GOLD, 8) + buttons((240, 290, 340, 390), GOLD), shoes=sdl)
figure('jalabiya', sandal(440, 1288, -1), sandal(560, 1288, 1), neck(500), arm(DOWN, WHITE, w=74), arm(flip(DOWN), WHITE, w=74), path(GOWN(200, 1196), WHITE), shift(band(GOLD, 8) + line('M400 190V420', GOLD, 8) + buttons((240, 290, 340, 390), GOLD)), line('M420 800L400 1190', INK, 6, .4), line('M580 800L600 1190', INK, 6, .4))
outfit('yellow_jersey', GOLD, band(GREEN, 12) + star(400, 300, 50) + line('M250 420H550', GREEN, 20) + line('M250 452H550', RED, 14), short=True, trousers=GREEN, shoes=snk(WHITE), R_=flip(HIP))
outfit('varsity_jacket', GREEN, line('M400 190V654', INK, 7) + band(GOLD, 22) + buttons((270, 360, 450, 540), GOLD) + star(490, 320, 36, GOLD), trousers=BLACKISH, shoes=snk(GOLD), L_=PHONE, inframe=f'<rect x="404" y="344" width="52" height="92" rx="10" fill="{BLACKISH}" {L}/>')
outfit('fugu_red', area(lambda x, y, w, h: fugu(x, y, w, h).replace('#26345F', '#9E2232')), '<g transform="translate(0 -4)">' + embroidery(400, 138) + '</g>', trousers=BLACKISH, shoes=sdl, b=840, sleeve='#9E2232')

# Sleeveless and wrapped looks
VB = 'M318 132C322 240 280 310 214 344L206 660H594L586 344C520 310 478 240 482 132Q400 290 318 132Z'
VF = 'M404 134C406 220 384 290 344 306L350 700H650L656 306C616 290 594 220 596 134Q500 270 404 134Z'
SKIN_TOP = path('M448 122C400 132 360 142 336 176L384 300H616L664 176C640 142 600 132 552 122Z', SKIN)
def vest(name, f, front, lower, **k):
    svg(f'body/{name}', 800, 640, neck(400), path(CHEST, SKIN), ARMS, fill('v', VB, f), front)
    figure(name, *lower, neck(500), SKIN_TOP, limb(k.get('l', DOWN), 52, SKIN), '' if k.get('over') else limb(k.get('r', flip(DOWN)), 52, SKIN), fill('v', k.get('cut', VF), f), shift(front), limb(k['r'], 52, SKIN) if k.get('over') else '')
bshorts = [limb('M428 840L424 1206', 66, SKIN), limb('M588 840L612 1202', 66, SKIN), limb('M434 650L424 880', 120, BLUE), limb('M566 650L596 880', 120, BLUE), path('M376 610H624V740H376Z', BLUE, ''), sneaker(424, 1286, -1, RED), sneaker(612, 1286, 1, RED)]
vest('basketball_vest', BLUE, line('M318 134Q400 290 482 134', GOLD, 9) + star(400, 370, 52, GOLD), bshorts, r=flip(HIP), over=True)
JUMP = 'M404 134C406 220 384 290 352 306L372 560L340 1180H486L500 760L514 1180H660L628 560L648 306C616 290 594 220 596 134Q500 270 404 134Z'
vest('ankara_jumpsuit', area(rings, 92, '#0E7C66', GOLD, NIGHT), line('M318 134Q400 290 482 134', NIGHT, 8), [sandal(412, 1284, -1), sandal(588, 1284, 1)], r=flip(HIP), over=True, cut=JUMP.replace('1180', '1200'))
vest('sundress', '#FFD166', line('M318 134Q400 290 482 134', WHITE, 8) + ''.join(circ(x, y, 13, WHITE) + circ(x, y, 5, ORANGE) for x, y in ((330, 400), (400, 350), (470, 400), (360, 480), (440, 480), (310, 560), (400, 560), (490, 560))), [limb('M440 900L430 1206', 60, SKIN), limb('M560 900Q580 1060 606 1202', 60, SKIN), sandal(430, 1284, -1), sandal(606, 1284, 1)], r=flip(HIP), over=True,
     cut='M404 134C406 220 384 290 356 306L384 520C350 680 280 820 260 960Q500 1010 740 960C720 820 650 680 616 520L644 306C616 290 594 220 596 134Q500 270 404 134Z')

def kaba(name, fn, trim, skirt, hem):
    svg(f'body/{name}', 800, 640, neck(400), path(CHEST, SKIN), ARMS, fill('k', K_BODY, fn), fill('l', puff(256, 1), fn), fill('r', puff(544, -1), fn), line('M286 164Q300 262 400 270Q500 262 514 164', INK, 20), line('M286 164Q300 262 400 270Q500 262 514 164', trim, 8))
    figure(name, sandal(440, 1288, -1), sandal(560, 1288, 1), neck(500), SKIN_TOP, limb(DOWN, 52, SKIN), fill('s', skirt, fn), line(hem, trim, 12), fill('k', 'M404 160Q416 258 500 264Q584 258 596 160L646 176L626 470L640 640Q500 680 360 640L374 470L354 176Z', fn), limb(flip(HIP), 52, SKIN),
           fill('l', 'M372 164C310 130 250 190 254 282C262 344 330 350 376 316Z', fn), fill('r', 'M628 164C690 130 750 190 746 282C738 344 670 350 624 316Z', fn), line('M404 160Q416 258 500 264Q584 258 596 160', INK, 18), line('M404 160Q416 258 500 264Q584 258 596 160', trim, 7))
def lace(x0, y0, w, h, base='#F2E9E1', a='#CDB9A6'):
    return rect(x0, y0, w, h, base) + ''.join(circ(x, y, 17, 'none', f'stroke="{a}" stroke-width="5"') + circ(x, y, 5, a) for x, y in grid(x0, y0, w, h, 62))
tall = area
kaba('lace_kaba', tall(lace), GOLD, SKIRT, 'M304 1200Q500 1230 696 1200')
kaba('kente_kaba', tall(lambda *a: kente(*a, 84, 92)), NIGHT, 'M372 620H628C700 800 740 1000 760 1196Q500 1240 240 1196C260 1000 300 800 372 620Z', 'M246 1190Q500 1232 754 1190')
kaba('purple_kaba', tall(fans, 96), GOLD, SKIRT, 'M304 1200Q500 1230 696 1200')
# A wax-print cloth worn like the kente one
WX = tall(diamonds, 104, '#17615A', GOLD, '#B3303A', CREAM)
svg('body/wax_cloth', 800, 640, neck(400), path(CHEST, SKIN), path('M336 152Q366 178 388 180M464 152Q434 178 412 180'), fill('w', WRAPPED, WX), fill('o', OVER, WX), fold('M500 150C512 320 470 500 420 640', 'M180 350C240 350 300 330 350 300', 'M640 260C656 380 650 520 640 640'))
figure('wax_cloth', sandal(430, 1284, -1), sandal(590, 1284, 1), neck(500), path('M448 122C400 132 360 142 336 176L338 420H664V176C640 142 600 132 552 122Q500 176 448 122Z', SKIN), fill('w', ROBE, WX), fill('o', ROLL, WX), fold('M584 150C604 330 590 560 540 780', 'M352 420C400 418 440 404 480 380', 'M560 1200C580 1100 600 980 640 860', 'M700 420C704 560 690 700 660 800'), limb(HIP, 54, SKIN))
# Boubou: a wide flowing gown
BB = 'M330 130C250 150 130 240 60 420L110 660H690L740 420C670 240 550 150 470 130Q400 240 330 130Z'
BOU = tall(batik, 150, '#6A2C70', '#F08A5D', '#F9ED69')
svg('body/boubou', 800, 640, neck(400), fill('b', BB, BOU), line('M330 132Q400 240 470 132', INK, 24), line('M330 132Q400 240 470 132', GOLD, 12), line('M200 400Q230 520 220 650', INK, 7, .5), line('M600 400Q570 520 580 650', INK, 7, .5))
figure('boubou', sandal(430, 1288, -1), sandal(570, 1288, 1), neck(500), circ(196, 640, 30, SKIN, L), circ(804, 640, 30, SKIN, L), fill('b', 'M430 130C350 150 250 300 150 600L240 660L260 1190Q500 1240 740 1190L760 660L850 600C750 300 650 150 570 130Q500 240 430 130Z', tall(batik, 150, '#6A2C70', '#F08A5D', '#F9ED69')), line('M430 132Q500 240 570 132', INK, 24), line('M430 132Q500 240 570 132', GOLD, 12), line('M330 440Q300 560 244 656', INK, 7), line('M670 440Q700 560 756 656', INK, 7), fold('M420 700Q400 960 390 1190', 'M580 700Q600 960 610 1190'))

# ---- doing things ------------------------------------------------------------
CHAIR = lambda c: path('M330 300Q500 260 670 300L690 660H310Z', c) + ''.join(line(f'M{x} 340V620', INK, 7, .5) for x in (420, 500, 580)) + path('M290 650H710L720 720H280Z', c) + line('M310 720L290 970', INK, 34) + line('M310 720L290 970', c, 18) + line('M690 720L710 970', INK, 34) + line('M690 720L710 970', c, 18)
def seated(name, behind, f, front, trousers, feet, *over, short=True, la='M350 208Q270 330 284 430Q320 540 400 620', ra=None):
    figure(name, behind, neck(500), top(f, front, 680), limb('M430 670L392 720L404 900', 84, trousers), limb('M570 670L608 720L596 900', 84, trousers), feet(404, -1), feet(596, 1), arm(la, f, CUFF if short else None), arm(ra or flip(la), f, CUFF if short else None), *over, d='sitting', h=1000)
low = lambda c: (lambda x, s: sneaker(x, 980, s, c)); lows = lambda x, s: sandal(x, 984, s)
# Every pose wears one of the outfits (see AvatarLook), so the close-up matches.
seated('plastic_chair', CHAIR('#3E7CB1'), GOLD, line('M346 136Q400 216 454 136', INK, 6), DENIM2, low(WHITE))
BOOK = path('M500 520Q430 480 360 510V640Q430 610 500 650Q570 610 640 640V510Q570 480 500 520Z', CREAM) + line('M500 522V648', INK, 7) + ''.join(line(f'M{x} {y}Q{x + 40} {y - 14} {x + 84} {y + 6}', INK, 5, .5) for x in (384, 524) for y in (550, 580))
seated('reading', CHAIR(ORANGE), TEAL, polo('#146A6E'), KHAKI, low(CREAM), BOOK, circ(366, 584, 26, SKIN, L), circ(634, 584, 26, SKIN, L), la='M350 208Q262 340 276 450Q300 560 366 584')
DRUM = path('M400 640Q500 600 600 640L572 820L596 950H404L428 820Z', '#9A6235') + f'<ellipse cx="500" cy="640" rx="102" ry="34" fill="{CREAM}" {L}/>' + ''.join(line(d, c, 9) for d, c in (('M412 700H588', RED), ('M418 730H582', GOLD), ('M424 760H576', GREEN))) + line('M430 660L450 800', INK, 5) + line('M570 660L550 800', INK, 5)
seated('drummer', f'<rect x="300" y="640" width="400" height="330" rx="16" fill="#B9794A" {L}/>', area(lambda x, y, w, h: fugu(x, y, w, h)), embroidery(400, 138), BLUE, lows, DRUM, circ(440, 606, 28, SKIN, L), limb('M706 470L590 560', 50, SKIN), circ(574, 572, 28, SKIN, L), la='M350 208Q250 330 270 430Q310 540 430 600')
CUP = path('M430 -70H570V10Q560 70 500 76Q440 70 430 10Z', GOLD) + line('M430 -46Q380 -40 392 10Q404 36 440 36', INK, 22) + line('M430 -46Q380 -40 392 10Q404 36 440 36', GOLD, 9) + line('M570 -46Q620 -40 608 10Q596 36 560 36', INK, 22) + line('M570 -46Q620 -40 608 10Q596 36 560 36', GOLD, 9) + path('M480 76H520V110H480Z', GOLD) + star(500, 0, 30)
figure('trophy', legs(LEG, OUT, GREEN), sneaker(424, 1286, -1, WHITE), sneaker(630, 1286, 1, WHITE), neck(500), arm(DOWN, GOLD, CUFF), top(GOLD, band(GREEN, 12) + star(400, 300, 50) + line('M250 420H550', GREEN, 20) + line('M250 452H550', RED, 14)), arm('M650 208Q772 320 786 262Q792 220 786 180', GOLD, CUFF), f'<g transform="translate(286 70)">{CUP}</g>')
DIE = f'<rect x="396" y="390" width="208" height="208" rx="40" fill="{WHITE}" {L}/>' + ''.join(circ(x, y, 19, RED) for x in (450, 550) for y in (440, 494, 548))
figure('big_die', legs(LEG, OUT, BLACKISH), sneaker(424, 1286, -1, GOLD), sneaker(630, 1286, 1, GOLD), neck(500), top(area(stripes, WHITE, RED), band(RED, 10)), DIE, arm('M350 208Q232 360 290 450Q330 510 396 520', area(stripes, WHITE, RED), CUFF), arm(flip('M350 208Q232 360 290 450Q330 510 396 520'), area(stripes, WHITE, RED), CUFF))
TRAY = f'<ellipse cx="500" cy="500" rx="176" ry="42" fill="{SILVER}" {L}/>' + ''.join(circ(x, y, 34, c, L) for x, y, c in ((400, 470, ORANGE), (470, 462, ORANGE), (540, 462, ORANGE), (608, 470, ORANGE), (434, 420, ORANGE), (504, 412, ORANGE), (574, 420, ORANGE))) + path('M324 502Q340 570 500 574Q660 570 676 502Q660 540 500 544Q340 540 324 502Z', SILVER)
figure('orange_seller', sandal(440, 1288, -1), sandal(560, 1288, 1), neck(500), fill('s', SKIRT, tall(rings, 92)), top(PINK, APRON, 680), TRAY, arm('M350 208Q232 340 256 440Q280 510 340 520', PINK, CUFF), arm(flip('M350 208Q232 340 256 440Q280 510 340 520'), PINK, CUFF))
figure('azonto', legs('M440 640Q352 830 430 980Q450 1100 396 1200', 'M560 640Q716 800 640 960Q606 1080 680 1190', BLACKISH, 90), sneaker(396, 1286, -1, GOLD), sneaker(680, 1276, 1, GOLD), neck(500), arm(UP, area(diamonds), 'M372 146C330 160 276 220 244 268L300 342L384 270Z'), top(area(diamonds), F_SHIRT, 680), arm('M650 208Q800 300 776 380Q730 440 640 420', area(diamonds), CUFF))
figure('arms_crossed', legs(LEG, OUT, DENIM2), sneaker(424, 1286, -1, WHITE), sneaker(630, 1286, 1, WHITE), neck(500), top(NIGHT, F_TEE), path('M352 160C310 190 280 300 300 380Q330 430 420 420L650 350', 'none'), limb('M346 220Q290 360 350 400Q450 420 600 356', 56, SKIN), limb('M654 220Q710 360 650 410Q550 440 404 366', 56, SKIN), path(sleeve('M350 208Q290 360 350 400'), NIGHT), path(sleeve('M650 208Q710 360 650 410'), NIGHT))
