import { all } from './art/all.js';
import {
  drawBust,
  drawCard,
  drawFigure,
  drawSticker,
  lookOf,
  type Avatar,
  type BustOptions,
  type CardOptions,
  type FigureOptions,
  type StickerOptions,
} from './draw.js';

export * from './core.js';

function art(path: string): string {
  const markup = all[path];
  if (markup === undefined) throw new Error(`There is no art called ${path}`);
  return markup;
}

/** A round sticker: head and shoulders on the avatar's background. */
export const stickerSvg = (avatar: Avatar, options: StickerOptions = {}): string =>
  drawSticker(lookOf(avatar), options, art);

/** The whole avatar in its pose, on a card. */
export const cardSvg = (avatar: Avatar, options: CardOptions = {}): string =>
  drawCard(lookOf(avatar), options, art);

/** Head and shoulders in a square, with nothing behind them. */
export const bustSvg = (avatar: Avatar, options: BustOptions = {}): string =>
  drawBust(lookOf(avatar), options, art);

/** The whole avatar in its pose, with nothing behind it. */
export const figureSvg = (avatar: Avatar, options: FigureOptions = {}): string =>
  drawFigure(lookOf(avatar), options, art);
