import { AvatarLook, type AvatarMood } from './look.js';
import { artPath, atomAt, type Atom } from './parts.js';
import { backgroundColor, cleanColor, defaultTheme, inkOn, type NnipaTheme } from './theme.js';

export interface SvgOptions {
  /** An expression to show instead of the avatar's own face. */
  mood?: AvatarMood;
  /**
   * What screen readers say, e.g. "Ama's avatar". Without one the picture is
   * decorative and hidden from them.
   */
  title?: string;
}

export interface BustOptions extends SvgOptions {
  /** Width and height in pixels. Defaults to 64. */
  size?: number;
}

export interface FigureOptions extends SvgOptions {
  /** Height in pixels; the width follows from the pose. Defaults to 240. */
  height?: number;
}

export interface StickerOptions extends SvgOptions {
  /** Width and height in pixels. Defaults to 64. */
  size?: number;
  theme?: Partial<NnipaTheme>;
}

export interface CardOptions extends SvgOptions {
  /** Width in pixels; the height follows. Defaults to 180. */
  width?: number;
  theme?: Partial<NnipaTheme>;
}

/** What to draw: a saved code, or a look. */
export type Avatar = string | AvatarLook;

/** Finds a piece of art by its path. */
export type Art = (path: string) => string;

export type Shot = 'closeUp' | 'fullBody';

export const lookOf = (avatar: Avatar): AvatarLook =>
  typeof avatar === 'string' ? AvatarLook.parse(avatar) : avatar;

// ── The template all art is drawn on, in SVG units ────────────────────────────

/** Side of the canvas the head parts share. */
const headCanvas = 600;

/** Where the neck meets the head, just behind the chin. */
const headNeck = { x: 300, y: 430 };

/** How far down a body canvas that same point is. */
const bodyNeckY = 75;

/** Faces with round eyes in the usual place, which can close. */
const canBlink = new Set([
  'smile',
  'grin',
  'sad',
  'smug',
  'thinking',
  'angry',
  'glam',
  'wise',
  'gap_tooth',
  'gold_tooth',
  'dimples',
  'freckles',
  'bored',
  'whistling',
  'plum_lips',
  'worried',
  'determined',
]);

interface Layers {
  body: Atom;
  head: Atom;
  face: Atom;
  eyesShut: boolean;
  /** Facial hair and accessory, if there are any. */
  extras: Atom[];
}

function layersOf(look: AvatarLook, shot: Shot, mood: AvatarMood): Layers {
  const own = look.faceFor('neutral');
  const eyesShut = mood === 'blink' && canBlink.has(own.name);
  return {
    body: shot === 'fullBody' ? look.poseAtom : look.outfitAtom,
    head: atomAt('head', look.head)!,
    face: eyesShut ? own : look.faceFor(mood),
    eyesShut,
    extras: [
      atomAt('facialHair', look.facialHair)!,
      atomAt('accessory', look.accessory)!,
    ].filter((atom) => atom.name !== 'none'),
  };
}

/** The paths of the art `look` needs. */
export function artFor(look: AvatarLook, shot: Shot, mood: AvatarMood = 'neutral'): string[] {
  const { body, head, face, extras } = layersOf(look, shot, mood);
  return [body, head, face, ...extras].map(artPath);
}

// ── SVG text ──────────────────────────────────────────────────────────────────

/** A number without needless digits. */
const n = (v: number) => String(Math.round(v * 1000) / 1000);

/** A scale, which has few digits to spare at small sizes. */
const scaled = (v: number) => `scale(${Number(v.toPrecision(8))})`;

const moved = (x: number, y: number) => `translate(${n(x)} ${n(y)})`;

const escapes: Record<string, string> = { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' };
const escape = (text: string) => text.replace(/[&<>"]/g, (c) => escapes[c]!);

function pixels(value: number, name: string): number {
  if (typeof value !== 'number' || !Number.isFinite(value) || value <= 0) {
    throw new RangeError(`${name} must be a number of pixels above 0, not ${value}`);
  }
  return value;
}

function svg(
  width: number,
  height: number,
  viewBox: readonly number[],
  title: string | undefined,
  inside: string,
): string {
  const label =
    title === undefined ? 'aria-hidden="true"' : `role="img" aria-label="${escape(title)}"`;
  const tooltip = title === undefined ? '' : `<title>${escape(title)}</title>`;
  return (
    `<svg xmlns="http://www.w3.org/2000/svg" width="${n(width)}" height="${n(height)}" ` +
    `viewBox="${viewBox.map(n).join(' ')}" ${label}>${tooltip}${inside}</svg>`
  );
}

// ── The avatar ────────────────────────────────────────────────────────────────

/**
 * Swaps the art's two stand-in colours: pure black is the pen, and pure white
 * is skin. Parts drawn without `skin` keep their white, for eyes and teeth.
 */
const recolor = (art: string, ink: string, skin?: string) =>
  art.replace(
    /\b(fill|stroke)="(#000000|#FFFFFF)"/gi,
    (same, attribute: string, color: string) => {
      const swap = color === '#000000' ? ink : skin;
      return swap ? `${attribute}="${swap}"` : same;
    },
  );

/** Closed eyelids over a face's round eyes. */
const eyelids = (ink: string, skin: string) =>
  [250, 350]
    .map(
      (x) =>
        `<ellipse cx="${x + 2}" cy="295.5" rx="28" ry="18.5" fill="${skin}"/>` +
        `<path d="M${x - 18} 294Q${x} 310 ${x + 18} 294" fill="none" stroke="${ink}" ` +
        'stroke-width="10" stroke-linecap="round"/>',
    )
    .join('');

interface Figure {
  /** In the units of the head canvas, which starts at 0, 0. */
  markup: string;
  left: number;
  width: number;
  height: number;
}

function drawLayers(look: AvatarLook, shot: Shot, mood: AvatarMood | undefined, art: Art): Figure {
  const { body, head, face, eyesShut, extras } = layersOf(look, shot, mood ?? 'neutral');
  const skin = look.skinColor;
  const ink = look.inkColor;
  const x = headNeck.x - body.width / 2;
  const y = headNeck.y - bodyNeckY;
  const left = Math.min(0, x);
  const markup =
    // The body goes underneath, so the neck tucks behind the face.
    `<g transform="${moved(x, y)}">${recolor(art(artPath(body)), ink, skin)}</g>` +
    recolor(art(artPath(head)), ink, skin) +
    recolor(art(artPath(face)), ink) +
    (eyesShut ? eyelids(ink, skin) : '') +
    extras.map((atom) => recolor(art(artPath(atom)), ink)).join('');
  return {
    markup,
    left,
    width: Math.max(headCanvas, x + body.width) - left,
    height: Math.max(headCanvas, y + body.height),
  };
}

/** The square of a close-up that's shown: no empty sides or lower chest. */
const bustSide = (bust: Figure) => Math.min(bust.width * 0.8, bust.height * 0.62);
const bustLeft = (side: number) => headNeck.x - side / 2;

// ── What goes around it ───────────────────────────────────────────────────────

/** A background colour with its printed pattern in faint ink. */
function backdrop(look: AvatarLook, theme: NnipaTheme, width: number, height: number): string {
  const color = backgroundColor(theme, look.background, look.seed);
  const ink = inkOn(color);
  const thickness = Math.max(1, width * 0.015);
  const gap = Math.max(5, width / 9);
  const line = (x1: number, y1: number, x2: number, y2: number) =>
    `<path d="M${n(x1)} ${n(y1)}L${n(x2)} ${n(y2)}"/>`;
  const lines = (strokeWidth: number, marks: string) =>
    `<g stroke="${ink}" stroke-opacity="0.14" stroke-width="${n(strokeWidth)}" ` +
    `stroke-linecap="round">${marks}</g>`;

  let printed = '';
  if (look.pattern === 1) {
    for (let y = gap / 2; y < height; y += gap) {
      for (let x = gap / 2; x < width; x += gap) {
        printed += `<circle cx="${n(x)}" cy="${n(y)}" r="${n(thickness * 1.1)}"/>`;
      }
    }
    printed = `<g fill="${ink}" fill-opacity="0.14">${printed}</g>`;
  } else if (look.pattern === 2) {
    for (let x = 0; x < width + thickness; x += gap) printed += line(x, 0, x, height);
    for (let y = 0; y < height + thickness; y += gap) printed += line(0, y, width, y);
    printed = lines(thickness, printed);
  } else if (look.pattern === 3) {
    for (let x = -height; x < width; x += gap * 1.4) printed += line(x, height, x + height, 0);
    printed = lines(thickness * 2.2, printed);
  }
  return `<rect width="${n(width)}" height="${n(height)}" fill="${color}"/>${printed}`;
}

/** An id for a clip shape. Named after its size, so any two that match are the same shape. */
const clipId = (kind: string, size: number) => `nnipa-${kind}-${n(size).replace('.', '_')}`;

export function drawBust(look: AvatarLook, options: BustOptions, art: Art): string {
  const size = pixels(options.size ?? 64, 'size');
  const bust = drawLayers(look, 'closeUp', options.mood, art);
  const side = bustSide(bust);
  return svg(size, size, [bustLeft(side), 0, side, side], options.title, bust.markup);
}

export function drawFigure(look: AvatarLook, options: FigureOptions, art: Art): string {
  const height = pixels(options.height ?? 240, 'height');
  const figure = drawLayers(look, 'fullBody', options.mood, art);
  return svg(
    (height * figure.width) / figure.height,
    height,
    [figure.left, 0, figure.width, figure.height],
    options.title,
    figure.markup,
  );
}

export function drawSticker(look: AvatarLook, options: StickerOptions, art: Art): string {
  const size = pixels(options.size ?? 64, 'size');
  const theme = { ...defaultTheme, ...options.theme };
  const border = size < 40 ? 1.4 : 2;
  const edge = Math.max(2, size * 0.05) + border;
  const inner = size - 2 * edge;
  if (inner <= 0) throw new RangeError(`size is too small for a sticker: ${size}`);

  const bust = drawLayers(look, 'closeUp', options.mood, art);
  const side = bustSide(bust);
  const clip = clipId('sticker', size);
  const middle = n(size / 2);
  const radius = n(inner / 2);
  return svg(
    size,
    size,
    [0, 0, size, size],
    options.title,
    `<clipPath id="${clip}"><circle cx="${radius}" cy="${radius}" r="${radius}"/></clipPath>` +
      `<circle cx="${middle}" cy="${middle}" r="${n((size - border) / 2)}" ` +
      `fill="${cleanColor(theme.card)}" stroke="${cleanColor(theme.ink)}" stroke-width="${border}"/>` +
      `<g transform="${moved(edge, edge)}" clip-path="url(#${clip})">` +
      backdrop(look, theme, inner, inner) +
      `<g transform="${scaled(inner / side)} ${moved(-bustLeft(side), 0)}">${bust.markup}</g></g>`,
  );
}

export function drawCard(look: AvatarLook, options: CardOptions, art: Art): string {
  const width = pixels(options.width ?? 180, 'width');
  const theme = { ...defaultTheme, ...options.theme };
  const border = 2;
  const pad = width * 0.06;
  const edge = pad + border;
  const innerWidth = width - 2 * edge;
  const innerHeight = innerWidth / 0.82;
  const height = 2 * border + pad * 2.4 + innerHeight;
  const roomWidth = innerWidth - width * 0.1;
  const roomHeight = innerHeight - width * 0.1;
  if (roomWidth <= 0) throw new RangeError(`width is too small for a card: ${width}`);

  const figure = drawLayers(look, 'fullBody', options.mood, art);
  const scale = Math.min(roomWidth / figure.width, roomHeight / figure.height);
  const x = (innerWidth - figure.width * scale) / 2;
  const y = (innerHeight - figure.height * scale) / 2;
  const clip = clipId('card', width);
  return svg(
    width,
    height,
    [0, 0, width, height],
    options.title,
    `<clipPath id="${clip}"><rect width="${n(innerWidth)}" height="${n(innerHeight)}" rx="3"/></clipPath>` +
      `<rect x="1" y="1" width="${n(width - border)}" height="${n(height - border)}" rx="7" ` +
      `fill="${cleanColor(theme.card)}" stroke="${cleanColor(theme.ink)}" stroke-width="${border}"/>` +
      `<g transform="${moved(edge, edge)}" clip-path="url(#${clip})">` +
      backdrop(look, theme, innerWidth, innerHeight) +
      `<g transform="${moved(x, y)} ${scaled(scale)} ${moved(-figure.left, 0)}">${figure.markup}</g></g>`,
  );
}
