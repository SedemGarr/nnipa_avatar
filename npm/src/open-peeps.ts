// Reads and writes the numbers open_peeps_avatar (0.4 and before) saved.

import type { AvatarLook } from './look.js';
import { atomAt, optionCount, type AvatarPart } from './parts.js';

/** One more than the largest open_peeps_avatar number. */
export const peepCodes = 5368365522616320;

// Each list is in open_peeps_avatar's order, naming the nnipa part that takes
// its place.

const heads = [
  'afro', 'bob', 'bob', 'bantu_knots', 'low_cut', 'duku', 'cornrows_bun', 'afro_puffs',
  'cornrows', 'box_braids', 'high_top', 'high_top', 'grey_bun', 'grey_afro', 'grey_low_cut',
  'hijab', 'long_waves', 'afro', 'straight_long', 'curly_fringe', 'bob', 'bob', 'long_waves',
  'curly_fringe', 'blonde_curls', 'ponytail', 'straight_long', 'mohawk', 'short_twists', 'bald',
  'bald', 'grey_balding', 'side_part_fade', 'low_cut', 'side_part_fade', 'short_twists',
  'low_cut', 'low_cut', 'finger_waves', 'side_part_fade', 'short_locs', 'kente_wrap',
  'short_twists', 'short_twists', 'beanie', 'straw_hat',
];

const faces = [
  'angry', 'shocked', 'bored', 'eyes_closed', 'wink', 'worried', 'worried', 'smug', 'kiss',
  'side_eye', 'determined', 'tongue_out', 'grin', 'eyes_closed', 'shocked', 'side_eye',
  'heart_eyes', 'heart_eyes', 'tongue_out', 'wise', 'angry', 'determined', 'smile', 'laugh',
  'joy_tears', 'gap_tooth', 'sad', 'side_eye', 'sleepy', 'angry',
];

const facialHair = [
  'none', 'chin_strap', 'beard', 'beard', 'long_beard', 'grey_beard', 'goatee', 'goatee',
  'moustache', 'handlebar', 'handlebar', 'moustache', 'moustache', 'moustache', 'moustache',
  'handlebar', 'grey_moustache',
];

const accessories = [
  'none', 'eyepatch', 'glasses', 'glasses', 'square_glasses', 'glasses', 'square_glasses',
  'sunglasses', 'sunglasses',
];

const outfits = [
  'blazer', 'ankara_shirt', 'kente_shirt', 'tee', 'kente_pocket_tee', 'ankara_dress',
  'striped_tee', 'puffer_jacket', 'polo', 'basketball_vest', 'hoodie', 'adinkra_tee',
  'batik_shirt', 'ankara_bomber', 'adinkra_tee', 'denim_jacket', 'cardigan', 'leather_jacket',
  'jersey', 'kente_pocket_tee', 'striped_tee', 'turtleneck', 'cardigan', 'tee', 'adinkra_tee',
  'adinkra_tee', 'adinkra_tee', 'jersey', 'turtleneck', 'adinkra_tee',
];

const skins = [0, 7, 7, 6, 5, 4, 1, 2];

/** The peep skin for each nnipa skin tone: the nearest shade. */
const peepSkins = [0, 6, 7, 7, 5, 4, 3, 1];

const wheelchair = 34;

/** The number that draws nearest to `look`. */
export function peepCode(look: AvatarLook): number {
  const find = (names: readonly string[], name: string, otherwise: number) => {
    const i = names.indexOf(name);
    return i < 0 ? otherwise : i;
  };
  const name = (part: 'head' | 'face' | 'facialHair' | 'accessory') => atomAt(part, look[part])!.name;

  const head = find(heads, name('head'), 0);
  const face = find(faces, name('face'), faces.indexOf('smile'));
  const hair = look.facialHair === 0 ? 0 : find(facialHair, name('facialHair'), 2);
  const accessory = find(accessories, name('accessory'), 0);
  const outfit = find(outfits, look.outfitAtom.name, -1) + 1;
  const pose = look.poseAtom.directory.endsWith('wheelchair') ? wheelchair : 0;
  const skin = peepSkins[look.skin] ?? peepSkins.at(-1)!;
  const ink = look.ink < 6 ? look.ink : 0;
  const background = look.background < 6 ? look.background : 0;
  const pattern = look.pattern < 4 ? look.pattern : 0;
  // Plain arithmetic: bit shifts are 32-bit.
  const ext = skin + 8 * (ink + 6 * (outfit + 31 * (pose + 35 * (background + 6 * pattern))));
  return ext * 2 ** 32 + head * 2 ** 24 + face * 2 ** 16 + hair * 2 ** 8 + accessory;
}

/** The parts of the look open_peeps_avatar draws for `code`, in code order. */
export function peepFields(code: number): number[] {
  const v = code < 0 ? 0 : code % peepCodes;
  const peep = v % 2 ** 32;
  let rest = Math.floor(v / 2 ** 32);
  const take = (slots: number) => {
    const i = rest % slots;
    rest = Math.floor(rest / slots);
    return i;
  };

  // Out-of-range parts wrap, as open_peeps_avatar reads them.
  const head = (peep >>> 24) % heads.length;
  const face = ((peep >>> 16) % 256) % faces.length;
  const hair = ((peep >>> 8) % 256) % facialHair.length;
  const accessory = (peep % 256) % accessories.length;
  const skin = take(8);
  const ink = take(6);
  const outfit = take(31);
  const pose = take(35);
  const background = take(6);
  const pattern = take(4);
  // An outfit picked for them was this one.
  const wore = outfit > 0 ? outfit - 1 : (head * 7 + face * 3 + hair) % outfits.length;

  const at = (part: AvatarPart, name: string) => {
    for (let i = 0; i < optionCount(part); i++) if (atomAt(part, i)?.name === name) return i;
    throw new Error(`No ${part} is called ${name}`);
  };
  return [
    at('head', heads[head]!),
    at('face', faces[face]!),
    at('facialHair', facialHair[hair]!),
    at('accessory', accessories[accessory]!),
    skins[skin]!,
    ink,
    at('outfit', outfits[wore]!),
    pose === wheelchair ? at('pose', 'wheelchair') : 0,
    background,
    pattern,
  ];
}
