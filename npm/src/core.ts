// What both entry points share.
export type {
  Avatar,
  BustOptions,
  CardOptions,
  FigureOptions,
  StickerOptions,
  SvgOptions,
} from './draw.js';
export { AvatarLook } from './look.js';
export type { AvatarLookOptions, AvatarMood, ShuffleOptions } from './look.js';
export { atomAt, avatarParts, inks, optionCount, skinTones } from './parts.js';
export type { Atom, AvatarPart } from './parts.js';
export { SeededRandom } from './random.js';
export type { RandomSource } from './random.js';
export type { AvatarStyle } from './style.js';
export { defaultTheme } from './theme.js';
export type { NnipaTheme } from './theme.js';
export { badgeFor, configureUnlocks } from './unlocks.js';
export type { AvatarUnlockRules } from './unlocks.js';

/** An SVG string as a `data:` URL, for `<img src>`. */
export const svgDataUrl = (svg: string): string => `data:image/svg+xml,${encodeURIComponent(svg)}`;
