"""Draws the wheelchair in every outfit, so changing clothes never means
leaving it (and, by importing them, all the other sets). Run from the package
root:

    python tool/draw_chair.py .
"""
from draw_new import *

STEEL = '#6C7A89'
PUSH = 'M350 208Q270 330 262 420Q262 500 280 560'
THIGHS = 'M430 670L392 720L404 900', 'M570 670L608 720L596 900'
# A long skirt or gown over the knees.
LAP_ = 'M356 560H644C716 640 700 800 690 900Q500 940 310 900C300 800 284 640 356 560Z'
BARE = path('M448 122C400 132 360 142 336 176L338 420H664V176C640 142 600 132 552 122Q500 176 448 122Z', SKIN)
BACK = f'<rect x="300" y="330" width="400" height="380" rx="26" fill="{BLACKISH}" {L}/>'
SEAT = path('M300 660H700V750H300Z', BLACKISH)
low_ = lambda shoe_: f'<g transform="translate(0 -314)">{shoe_(404, -1)}{shoe_(596, 1)}</g>'
RESTS = line('M330 982H460', STEEL, 18) + line('M540 982H670', STEEL, 18)
WHITES = lambda x, s: sneaker(x, 1286, s, WHITE)

def chair(name, torso, legs_, shoes, arms, behind=''):
    svg(f'pose/wheelchair/{name}', 1000, 1000, BACK, behind, neck(500), SEAT, *torso[0], legs_, low_(shoes or WHITES), *torso[1], RESTS, wheel(244), wheel(756), *arms)

def trousers_(c, w=84): return ''.join(limb(d, w, c) for d in THIGHS)
def shorts_(c): return ''.join(limb(d, 70, SKIN) for d in THIGHS) + limb('M430 670L392 720L396 780', 96, c) + limb('M570 670L608 720L604 780', 96, c)
def sleeves_(c, short=False, w=56): return [arm(PUSH, c, CUFF if short else None, w), arm(flip(PUSH), c, flip(CUFF) if short else None, w)]
skin_arms = [limb(PUSH, 52, SKIN), limb(flip(PUSH), 52, SKIN)]
def dressed(name, f, front, legs_, shoes=None, short=False, sleeve=None, behind='', w=56):
    """An ordinary top, with the legs below it."""
    chair(name, ([top(f, front, 680)], []), legs_, shoes, sleeves_(sleeve or f, short, w), behind)
def gown(name, f, front, shoes, w=70, over=''):
    """One long piece, over the knees."""
    chair(name, ([], [fill('g', LAP_, f), top(f, '', 600).replace(L, '') if isinstance(f, str) else '', fill('t', PT(640), f), shift(front), over]), '', shoes, sleeves_(f, w=w))

for name, o in WORN.items():
    if name in ('jalabiya',): continue
    dressed(name, o['f'], o['front'], trousers_(o['trousers']), o['shoes'], o['short'], o['sleeve'])

P = area(diamonds)
dressed('tee', GOLD, line('M346 136Q400 216 454 136', INK, 6), trousers_(DENIM), sho, True)
dressed('ankara_shirt', P, F_SHIRT, trousers_(DENIM), None, True)
dressed('hoodie', '#4C6075', F_HOOD, trousers_(BLACKISH), behind=path('M390 170C370 60 430 30 500 30S630 60 610 170Z', '#3B4A5A'))
dressed('jersey', WHITE, F_JERSEY, shorts_(RED), snk(GOLD), True)
dressed('adinkra_tee', NIGHT, F_TEE, trousers_(DENIM2), snk(RED), True)
dressed('denim_jacket', DENIM2, F_DENIM, trousers_(BLACKISH), snk('#E4572E'))
dressed('blazer', BLUE, F_BLAZER, trousers_(BLUE), sho)
dressed('tracksuit', RED, F_TRACK, trousers_(RED))
dressed('puffer_jacket', ORANGE, '', trousers_(DENIM), w=82)
chair('puffer_jacket', ([path(PT(680), ORANGE), QF, shift(band(ORANGE, 34) + line('M400 200V654', INK, 9))], []), trousers_(DENIM), None, sleeves_(ORANGE, w=82))
FG = area(lambda x, y, w, h: fugu(x, y, w, h))
dressed('fugu', FG, embroidery(400, 138), trousers_(BLUE), sdl, True)

gown('kaftan', '#2F7563', F_KAFTAN, sdl)
gown('jalabiya', WHITE, band(GOLD, 8) + line('M400 190V420', GOLD, 8) + buttons((240, 290, 340, 390), GOLD), sdl, 74)
gown('graduation_gown', '#23213A', STOLE, sho, 80)
gown('judge_robe', ROBE, JUDGE, sho, 80)

# Cloths worn over one shoulder.
def cloth(name, f, tf, tf2):
    part = lambda i, d, t: clip(i, d, f(d), t) if t else clip(i, d, f(d))
    drape = 'M338 318C420 316 504 250 540 122C600 134 642 146 664 178C716 240 730 420 700 560C730 680 700 800 690 900Q500 940 310 900C300 800 270 680 310 560C310 480 316 390 338 318Z'
    roll = 'M540 122C590 132 626 142 654 166C664 330 640 480 590 640C540 600 510 500 528 420C552 320 552 240 540 122Z'
    chair(name, ([BARE], [part('w', drape, tf), part('o', roll, tf2), fold('M300 600Q400 690 470 660', 'M700 580Q640 690 540 670', 'M400 720Q390 820 400 900', 'M600 720Q620 820 600 900')]), '', sdl, skin_arms)
cloth('kente_cloth', lambda d: kente(150, -60, 750, 1150, 88, 100), 'rotate(-7 500 560)', 'rotate(13 560 400)')
cloth('wax_cloth', WX, '', '')

# Sleeveless
def bare(name, f, front, legs_, shoes, lap=None):
    chair(name, ([SKIN_TOP], [fill('s', lap, f) if lap else '', fill('v', VF.replace('700', '680'), f), shift(front)]), legs_, shoes, skin_arms)
neckline = lambda c, w: line('M318 134Q400 290 482 134', c, w)
bare('basketball_vest', BLUE, neckline(GOLD, 9) + star(400, 370, 52, GOLD), shorts_(BLUE), snk(RED))
bare('ankara_jumpsuit', area(rings, 92, '#0E7C66', GOLD, NIGHT), neckline(NIGHT, 8), '', sdl, 'M350 620H650L666 720L650 900H546L534 770H466L454 900H350L334 720Z')
bare('sundress', '#FFD166', neckline(WHITE, 8) + ''.join(circ(x, y, 13, WHITE) + circ(x, y, 5, ORANGE) for x, y in ((330, 400), (400, 350), (470, 400), (360, 480), (440, 480), (310, 560), (400, 560), (490, 560))), '', sdl, LAP_)

# Kaba and slit: a fitted blouse with puffed sleeves
def seated_kaba(name, f, trim):
    scoop = 'M404 160Q416 258 500 264Q584 258 596 160'
    chair(name, ([SKIN_TOP], [fill('s', LAP_, f), line('M316 886Q500 922 684 886', trim, 10), fill('k', scoop + 'L646 176L626 470L640 620Q500 660 360 620L374 470L354 176Z', f)]), '', sdl,
          skin_arms + [fill('l', 'M372 164C310 130 250 190 254 282C262 344 330 350 376 316Z', f), fill('r', 'M628 164C690 130 750 190 746 282C738 344 670 350 624 316Z', f), line(scoop, INK, 18), line(scoop, trim, 7)])
seated_kaba('kaba', area(rings), GOLD)
seated_kaba('lace_kaba', area(lace), GOLD)
seated_kaba('kente_kaba', area(lambda *a: kente(*a, 84, 92)), NIGHT)
seated_kaba('purple_kaba', area(fans, 96), GOLD)

# The off-shoulder dress, in the same places as its bust
RF = 'M290 250Q500 200 710 250L720 340Q690 366 664 342Q630 376 594 344Q560 378 524 346Q490 378 452 344Q416 376 380 342Q340 366 280 340Z'
chair('ankara_dress', ([BARE], [fill('s', LAP_, area(fans)), fill('b', 'M356 320H644L626 480L644 620H356L374 480Z', area(fans))]), '', sdl, skin_arms + [fill('r', RF, area(fans))])

# The boubou's sleeves hang wide
BO = tall(batik, 150, '#6A2C70', '#F08A5D', '#F9ED69')
chair('boubou', ([], [fill('b', 'M430 130C350 150 260 290 200 520L300 640L310 900Q500 940 690 900L700 640L800 520C740 290 650 150 570 130Q500 240 430 130Z', BO),
      line('M430 132Q500 240 570 132', INK, 24), line('M430 132Q500 240 570 132', GOLD, 12), line('M340 420Q320 540 300 636', INK, 7), line('M660 420Q680 540 700 636', INK, 7)]), '', sdl,
      [circ(262, 590, 28, SKIN, L), circ(738, 590, 28, SKIN, L)])

bare('kente_slip', area(lambda *a: kente(*a, 70, 80)), neckline(NIGHT, 8), '', sdl, LAP_)
seated_kaba('smock_kaba', area(SMOCK), GOLD)

# The short dresses stop above the knee
SHORT_LAP = 'M356 560H644C694 620 700 700 692 780Q500 822 308 780C300 700 306 620 356 560Z'
short_legs = ''.join(limb(d, 62, SKIN) for d in THIGHS)
chair('slip_dress', ([BARE_TOP, STRAPS(100)], [path('M418 208Q456 242 500 246Q544 242 582 208Q596 290 646 310L640 560C694 620 700 720 692 830Q500 872 308 830C300 720 306 620 360 560L354 310Q404 290 418 208Z', SATIN), shift(COWL), line('M380 600Q340 700 348 810', SHEEN, 10)]), short_legs, sdl, skin_arms)
chair('tennis_dress', ([SKIN_TOP], [path(SHORT_LAP, WHITE), *[line(f'M{x} 570L{500 + (x - 500) * 1.5:.0f} 790', INK, 6, .55) for x in (400, 450, 500, 550, 600)], line('M318 762Q500 802 682 762', RED, 9), path(VF.replace('V700H344', '').replace('L350 700H650', 'L360 560H640'), WHITE), line('M362 556H638', NIGHT, 16), shift(TENNIS)]), short_legs, None, skin_arms)
chair('denim_dress', ([], [top(TEE_STRIPES, PINAFORE.replace('V654', 'V560'), 580), path(SHORT_LAP, DENIM2), line('M320 758Q500 796 680 758', CREAM, 5), line('M500 580V800', '#3B6596', 7)]), short_legs, snk(RED), sleeves_(TEE_STRIPES, True))
chair('tiered_dress', ([SKIN_TOP], [path(SHORT_LAP, LILAC), *[line(f'M{x} 700L{500 + (x - 500) * 1.08:.0f} 760', VIOLET, 6, .7) for x in range(350, 660, 50)], line('M304 680Q500 716 696 680', INK, 8), path(SQUARE + 'L646 176L632 460L640 570Q500 596 360 570L368 460L354 176Z', LILAC)]), short_legs, None, skin_arms + [PUFFS, TIER_NECK])

outfits = {p.stem for p in (root / 'body').glob('*.svg')}
seated_ = {p.stem for p in (root / 'pose/wheelchair').glob('*.svg')}
assert outfits == seated_, outfits ^ seated_
