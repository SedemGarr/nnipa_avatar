import { data } from './generated/data.js';
import { atomAt, type AvatarPart } from './parts.js';

/**
 * The feel of a shuffled look. It only steers a shuffle: it isn't saved in
 * the avatar, and any part can still be chosen.
 */
export type AvatarStyle = 'any' | 'feminine' | 'masculine';

type Names = Partial<Record<AvatarPart, readonly string[]>>;

const own: Record<AvatarStyle, Names> = data.styles;
const others: Record<AvatarStyle, Names> = {
  any: {},
  feminine: own.masculine,
  masculine: own.feminine,
};

function has(names: Names, part: AvatarPart, i: number): boolean {
  const atom = atomAt(part, i);
  return atom !== null && (names[part]?.includes(atom.name) ?? false);
}

/** Whether a shuffle in `style` may draw option `i` of `part`. */
export const styleAllows = (style: AvatarStyle, part: AvatarPart, i: number): boolean =>
  !has(others[style], part, i);

/** Whether option `i` of `part` belongs to `style` alone. */
export const styleOwns = (style: AvatarStyle, part: AvatarPart, i: number): boolean =>
  has(own[style], part, i);
