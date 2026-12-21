import { data } from './generated/data.js';
import { SeededRandom } from './random.js';

/** Colours for what's around the avatar, as `#rgb` or `#rrggbb`. */
export interface NnipaTheme {
  /** The sticker's edge and the card's backing. */
  card: string;
  /** Outlines. */
  ink: string;
  /** Background options 1 to 5. */
  backgrounds: readonly string[];
  /** Background option 0. Defaults to a colour derived from the avatar's seed. */
  classicBackground?: (seed: number) => string;
}

/** The colours the Flutter package shows in an app without a theme of its own. */
export const defaultTheme: NnipaTheme = {
  card: data.theme.card,
  ink: data.theme.ink,
  backgrounds: data.theme.backgrounds,
};

/** Red, green and blue, from 0 to 1. */
type Rgb = [number, number, number];

function rgb(color: string): Rgb {
  const short = /^#[0-9a-f]{3}$/i.test(color);
  if (!short && !/^#[0-9a-f]{6}$/i.test(color)) {
    throw new TypeError(`Colours must be written as #rgb or #rrggbb, not ${color}`);
  }
  const digits = short ? color.replace(/[0-9a-f]/gi, '$&$&') : color;
  const channel = (i: number) => parseInt(digits.slice(i, i + 2), 16) / 255;
  return [channel(1), channel(3), channel(5)];
}

const hex = (color: Rgb): string =>
  `#${color.map((c) => Math.round(c * 255).toString(16).padStart(2, '0')).join('')}`;

/** Checks a colour and tidies it up, so nothing else can end up in the SVG. */
export const cleanColor = (color: string): string => hex(rgb(color));

/** A vivid colour from a seed. */
function colorFromSeed(seed: number): Rgb {
  const random = new SeededRandom(seed);
  const hue = random.nextDouble() * 360;
  const saturation = 0.75 + random.nextDouble() * 0.2;
  const lightness = 0.5 + random.nextDouble() * 0.15;
  const spread = saturation * Math.min(lightness, 1 - lightness);
  const channel = (offset: number) => {
    const k = (offset + hue / 30) % 12;
    const c = lightness - spread * Math.max(-1, Math.min(k - 3, 9 - k, 1));
    // Flutter rounds to whole steps here.
    return Math.round(c * 255) / 255;
  };
  return [channel(0), channel(8), channel(4)];
}

/** The colour of background option `index`; `seed` picks the classic one. */
export function backgroundColor(theme: NnipaTheme, index: number, seed: number): string {
  const chosen = index > 0 ? theme.backgrounds[index - 1] : undefined;
  if (chosen !== undefined) return cleanColor(chosen);
  if (theme.classicBackground) return cleanColor(theme.classicBackground(seed));
  const over = colorFromSeed(seed);
  const under = rgb(theme.card);
  // `1 - 0.55` isn't quite 0.45, and rounds as Flutter's does.
  const mix = (i: 0 | 1 | 2) => 0.55 * over[i] + (1 - 0.55) * under[i];
  return hex([mix(0), mix(1), mix(2)]);
}

/** WCAG relative luminance. */
function luminance(color: string): number {
  const linear = (c: number) => (c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4);
  const [r, g, b] = rgb(color);
  return 0.2126 * linear(r) + 0.7152 * linear(g) + 0.0722 * linear(b);
}

/** Whichever ink, light or dark, contrasts more with `background`. */
export function inkOn(background: string): string {
  const light = '#fffbf2';
  const dark = '#1a1a1a';
  const l = luminance(background) + 0.05;
  return (luminance(light) + 0.05) / l >= l / (luminance(dark) + 0.05) ? light : dark;
}
