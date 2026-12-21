import { loaders } from './art/loaders.js';
import {
  artFor,
  drawBust,
  drawCard,
  drawFigure,
  drawSticker,
  lookOf,
  type Art,
  type Avatar,
  type BustOptions,
  type CardOptions,
  type FigureOptions,
  type Shot,
  type StickerOptions,
  type SvgOptions,
} from './draw.js';
import type { AvatarLook } from './look.js';

export * from './core.js';

/** Loads the art one picture needs, then draws it. */
async function load<T extends SvgOptions>(
  avatar: Avatar,
  shot: Shot,
  draw: (look: AvatarLook, options: T, art: Art) => string,
  options: T,
): Promise<string> {
  const look = lookOf(avatar);
  const art = new Map<string, string>();
  await Promise.all(
    artFor(look, shot, options.mood).map(async (path) => {
      const loader = loaders[path];
      if (!loader) throw new Error(`There is no art called ${path}`);
      art.set(path, (await loader()).default);
    }),
  );
  return draw(look, options, (path) => art.get(path)!);
}

/** A round sticker: head and shoulders on the avatar's background. */
export const stickerSvg = (avatar: Avatar, options: StickerOptions = {}): Promise<string> =>
  load(avatar, 'closeUp', drawSticker, options);

/** The whole avatar in its pose, on a card. */
export const cardSvg = (avatar: Avatar, options: CardOptions = {}): Promise<string> =>
  load(avatar, 'fullBody', drawCard, options);

/** Head and shoulders in a square, with nothing behind them. */
export const bustSvg = (avatar: Avatar, options: BustOptions = {}): Promise<string> =>
  load(avatar, 'closeUp', drawBust, options);

/** The whole avatar in its pose, with nothing behind it. */
export const figureSvg = (avatar: Avatar, options: FigureOptions = {}): Promise<string> =>
  load(avatar, 'fullBody', drawFigure, options);
