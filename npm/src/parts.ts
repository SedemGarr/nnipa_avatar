import { data } from './generated/data.js';

/** The parts of an avatar people can change. */
export type AvatarPart =
  | 'head'
  | 'face'
  | 'facialHair'
  | 'accessory'
  | 'outfit'
  | 'pose'
  | 'skin'
  | 'ink'
  | 'background'
  | 'pattern';

/** One piece of art, and the size of the canvas it's drawn on. */
export interface Atom {
  readonly name: string;
  readonly directory: string;
  readonly width: number;
  readonly height: number;
}

type AtomEntry = readonly [path: string, width: number, height: number] | null;

const entries = data.parts as Record<AvatarPart, readonly AtomEntry[]>;

/** Every part, in the order an editor would show them. */
export const avatarParts = Object.keys(entries) as readonly AvatarPart[];

function toAtom(entry: AtomEntry): Atom | null {
  if (!entry) return null;
  const [path, width, height] = entry;
  const slash = path.lastIndexOf('/');
  return { name: path.slice(slash + 1), directory: path.slice(0, slash), width, height };
}

const atoms = {} as Record<AvatarPart, readonly (Atom | null)[]>;
for (const part of avatarParts) atoms[part] = entries[part].map(toAtom);

/**
 * How many options `part` has. For outfits and poses that includes 0, "picked
 * for you".
 */
export function optionCount(part: AvatarPart): number {
  return atoms[part].length;
}

/**
 * The art for option `i` of `part`, or null for "picked for you" and for
 * parts that aren't art, such as the skin tone.
 */
export function atomAt(part: AvatarPart, i: number): Atom | null {
  return atoms[part][i] ?? null;
}

/** Where an atom's art is kept. */
export const artPath = (atom: Atom): string => `${atom.directory}/${atom.name}`;

/** Skin tones, as `#rrggbb`. */
export const skinTones: readonly string[] = data.colors.skinTones;

/** Pen colours for lines and hair, as `#rrggbb`. 0 is black. */
export const inks: readonly string[] = data.colors.inks;
