import { maxCodeLength, readCode, writeCode } from './code.js';
import { data } from './generated/data.js';
import { peepCode, peepCodes, peepFields } from './open-peeps.js';
import { atomAt, inks, optionCount, skinTones, type Atom, type AvatarPart } from './parts.js';
import { mathRandom, SeededRandom, type RandomSource } from './random.js';
import { styleAllows, styleOwns, type AvatarStyle } from './style.js';
import { badgeFor, isUnlocked } from './unlocks.js';

const notShuffled: Partial<Record<AvatarPart, readonly string[]>> = data.notShuffled;

/** Whether a shuffle may draw option `i` of `part`: costumes it never does. */
function shuffles(part: AvatarPart, i: number): boolean {
  const atom = atomAt(part, i);
  return atom === null || !(notShuffled[part]?.includes(atom.name) ?? false);
}

/** A passing expression, shown instead of the avatar's own face. */
export type AvatarMood =
  | 'neutral'
  | 'happy'
  | 'laughing'
  | 'sad'
  | 'shocked'
  | 'smug'
  | 'thinking'
  | 'blink';

/** The option chosen for each part. Parts left out are 0. */
export type AvatarLookOptions = Partial<Record<AvatarPart, number>>;

export interface ShuffleOptions {
  /** Where the randomness comes from. Defaults to `Math.random`. */
  random?: RandomSource;
  /** Parts to leave as they are. */
  keep?: Iterable<AvatarPart>;
  /** Badges the player has, for items locked with `configureUnlocks`. */
  earnedBadges?: Iterable<number>;
  style?: AvatarStyle;
}

/**
 * The parts in the order codes keep them. New ones go at the end: their
 * position is what a code means.
 */
const codeOrder = [
  'head',
  'face',
  'facialHair',
  'accessory',
  'skin',
  'ink',
  'outfit',
  'pose',
  'background',
  'pattern',
] as const satisfies readonly AvatarPart[];

/** How many of those make up the person, rather than the backdrop. */
const personParts = 8;

/** Slots per part in the numbers saved before codes were strings. */
const numberSlots = [128, 64, 32, 64, 16, 16, 128, 64, 16, 6];

const wheelchair = 'wheelchair';

/** The whole numbers from `from` up to, but not including, `to`. */
const range = (from: number, to: number) => Array.from({ length: to - from }, (_, i) => from + i);

/** The poses dressed in `outfit`, leaving out costumes. */
const posesWearing = (outfit: number) =>
  range(1, optionCount('pose')).filter(
    (i) => AvatarLook.outfitWornBy(i) === outfit && shuffles('pose', i),
  );

const isHijab = (head: number) => atomAt('head', head)!.name.includes('hijab');

/** A look from numbers that may be missing, or be options this version doesn't have. */
function fromFields(fields: readonly number[]): AvatarLook {
  const options: AvatarLookOptions = {};
  codeOrder.forEach((part, i) => {
    const v = fields[i] ?? 0;
    options[part] = v < optionCount(part) ? v : 0;
  });
  return new AvatarLook(options);
}

/**
 * Everything about an avatar. A look never changes: the methods that alter
 * one return a new look.
 *
 * Save {@link code}, and read it back with {@link AvatarLook.parse}.
 */
export class AvatarLook {
  readonly head: number;
  readonly face: number;
  readonly facialHair: number;
  readonly accessory: number;
  /** Position in `skinTones`. */
  readonly skin: number;
  /** Position in `inks`. 0 is black. */
  readonly ink: number;
  /** 0 is picked for you. A pose with its own clothes goes first: see {@link wornOutfit}. */
  readonly outfit: number;
  /** 0 is picked for you. */
  readonly pose: number;
  /** 0 is a colour derived from the avatar, else one of the theme's. */
  readonly background: number;
  /** 0 is plain, 1 dots, 2 grid, 3 stripes. */
  readonly pattern: number;

  /** Throws a RangeError if a part doesn't have the option it's given. */
  constructor(options: AvatarLookOptions = {}) {
    const option = (part: AvatarPart) => {
      const i = options[part] ?? 0;
      if (!Number.isInteger(i) || i < 0 || i >= optionCount(part)) {
        throw new RangeError(
          `${part} must be a whole number from 0 to ${optionCount(part) - 1}, not ${i}`,
        );
      }
      return i;
    };
    this.head = option('head');
    this.face = option('face');
    this.facialHair = option('facialHair');
    this.accessory = option('accessory');
    this.skin = option('skin');
    this.ink = option('ink');
    this.outfit = option('outfit');
    this.pose = option('pose');
    this.background = option('background');
    this.pattern = option('pattern');
  }

  // ── Codes ─────────────────────────────────────────────────────────────────

  /** The longest code {@link parse} reads; anything longer is not a look. */
  static readonly maxCodeLength = maxCodeLength;

  private get fields(): number[] {
    return codeOrder.map((part) => this[part]);
  }

  /** This look as a short, versioned string, e.g. `n1AQIDBA`. */
  get code(): string {
    return writeCode(this.fields);
  }

  /**
   * Reads a {@link code}. Any string is fine: parts this version doesn't have
   * fall back to the first option or none, and a string that isn't a code
   * gives a look of its own that's the same every time.
   */
  static parse(code: string): AvatarLook {
    const fields = readCode(code);
    if (fields) return fromFields(fields);
    let h = 0;
    for (let i = 0; i < code.length; i++) h = (h * 31 + code.charCodeAt(i)) % 0x7fffffff;
    return new AvatarLook().shuffled({ random: new SeededRandom(h) });
  }

  /** Whether {@link parse} reads `code` as a look, rather than standing in for it. */
  static isCode(code: string): boolean {
    return readCode(code) !== null;
  }

  /**
   * Reads anything an app may have saved: a {@link code}, or a number from
   * open_peeps_avatar. Anything else gives the first look.
   */
  static from(saved: unknown): AvatarLook {
    if (typeof saved === 'string') return AvatarLook.parse(saved);
    if (typeof saved !== 'number' || !Number.isFinite(saved)) return new AvatarLook();
    const number = Math.trunc(saved);
    if (number < peepCodes) return fromFields(peepFields(number));
    let rest = number - peepCodes;
    return fromFields(
      numberSlots.map((slots) => {
        const i = rest % slots;
        rest = Math.floor(rest / slots);
        return i;
      }),
    );
  }

  /** The nearest open_peeps_avatar number, for apps that still read those. */
  get peepCode(): number {
    return peepCode(this);
  }

  /** A number that comes from the person alone, not the background. */
  get seed(): number {
    return this.fields.slice(0, personParts).reduce((h, v) => (h * 131 + v) % 0x3fffffff, 17);
  }

  /** Whether `other` is the same look. */
  equals(other: AvatarLook): boolean {
    return other.code === this.code;
  }

  /** The {@link code}. */
  toString(): string {
    return this.code;
  }

  /** The {@link code}, so looks can go straight into JSON. */
  toJSON(): string {
    return this.code;
  }

  // ── Parts ─────────────────────────────────────────────────────────────────

  /** The face to draw for `mood`: the avatar's own when neutral. */
  faceFor(mood: AvatarMood): Atom {
    const own = atomAt('face', this.face)!;
    if (mood === 'neutral') return own;
    const name = data.moods[mood];
    const faces = range(0, optionCount('face')).map((i) => atomAt('face', i)!);
    return faces.find((atom) => atom.name === name) ?? own;
  }

  /**
   * The outfit option that pose option `pose` comes dressed in, or 0 if it
   * wears whatever the avatar does.
   */
  static outfitWornBy(pose: number): number {
    return data.outfitWornBy[pose] ?? 0;
  }

  /** The outfit on show: the pose's clothes if it comes with some, else {@link outfit}. */
  get wornOutfit(): number {
    return AvatarLook.outfitWornBy(this.pose) || this.outfit;
  }

  /** {@link wornOutfit}, or the one that's picked for you: only free ones are. */
  private get shownOutfit(): number {
    if (this.wornOutfit > 0) return this.wornOutfit;
    const free = range(1, optionCount('outfit')).filter(
      (i) => badgeFor('outfit', i) === null && shuffles('outfit', i),
    );
    const picked = free[(this.head * 7 + this.face * 3 + this.facialHair) % free.length];
    if (picked === undefined) throw new Error('Every outfit is locked, so none can be picked');
    return picked;
  }

  /** The outfit to draw, close up. */
  get outfitAtom(): Atom {
    return atomAt('outfit', this.shownOutfit)!;
  }

  /** The pose to draw, head to toe. It always wears {@link outfitAtom}. */
  get poseAtom(): Atom {
    const outfit = this.shownOutfit;
    const clothes = atomAt('outfit', outfit)!;
    if (this.pose > 0) {
      const atom = atomAt('pose', this.pose)!;
      return atom.name === wheelchair
        ? { ...atom, name: clothes.name, directory: `pose/${wheelchair}` }
        : atom;
    }
    const wearing = posesWearing(outfit);
    const match = wearing.find((i) => badgeFor('pose', i) === null) ?? wearing[0];
    // Outfits without a pose of their own have a drawing of them standing.
    return match === undefined
      ? { ...atomAt('pose', 1)!, name: clothes.name }
      : atomAt('pose', match)!;
  }

  get skinColor(): string {
    return skinTones[this.skin]!;
  }

  get inkColor(): string {
    return inks[this.ink]!;
  }

  /** The option on show for `part`. For the outfit that's {@link wornOutfit}. */
  optionFor(part: AvatarPart): number {
    return part === 'outfit' ? this.wornOutfit : this[part];
  }

  /**
   * This look with option `i` of `part`, as if a player chose it. The outfit
   * and the pose share one set of clothes, so either brings the other along.
   */
  withPart(part: AvatarPart, i: number): AvatarLook {
    if (part === 'outfit') {
      // A pose in other clothes gives way to one picked to match.
      const worn = AvatarLook.outfitWornBy(this.pose);
      return this.copyWith({ outfit: i, pose: worn === 0 || worn === i ? this.pose : 0 });
    }
    if (part === 'pose') {
      return this.copyWith({ pose: i, outfit: AvatarLook.outfitWornBy(i) || this.wornOutfit });
    }
    return this.copyWith({ [part]: i });
  }

  /** This look with exactly these options replaced. See also {@link withPart}. */
  copyWith(options: AvatarLookOptions): AvatarLook {
    const next: AvatarLookOptions = {};
    for (const part of codeOrder) next[part] = options[part] ?? this[part];
    return new AvatarLook(next);
  }

  // ── Shuffling ─────────────────────────────────────────────────────────────

  /**
   * A random look. Most have no facial hair or accessory, and most poses are
   * plain ones. The pen is always black, unless it's kept. Keeping the pose
   * keeps its clothes, and the other way round.
   */
  shuffled(options: ShuffleOptions = {}): AvatarLook {
    // The order of the draws matters: it's what makes a seed give the same
    // look here and in the Flutter package.
    const { random = mathRandom, style = 'any' } = options;
    const keep = new Set(options.keep);
    const earned = new Set(options.earnedBadges);
    const oneOf = (from: readonly number[]) => from[random.nextInt(from.length)]!;

    const pick = (part: AvatarPart, from = 0): number => {
      if (keep.has(part)) return this[part];
      const unlocked = range(from, optionCount(part)).filter(
        (i) => isUnlocked(part, i, earned) && shuffles(part, i),
      );
      const styled = unlocked.filter((i) => styleAllows(style, part, i));
      const own = styled.filter((i) => styleOwns(style, part, i));
      // Few clothes belong to one style, so they'd hardly ever come up.
      const dressUp = part === 'outfit' && own.length > 0 && random.nextInt(5) < 2;
      if (dressUp) return oneOf(own);
      return oneOf(styled.length > 0 ? styled : unlocked);
    };
    const pickOptional = (part: AvatarPart) =>
      !keep.has(part) && random.nextInt(5) < 3 ? 0 : pick(part);

    let outfit = keep.has('outfit') ? this.wornOutfit : pick('outfit', 1);
    let pose = this.pose;
    if (!keep.has('pose')) {
      const matching =
        outfit > 0 ? posesWearing(outfit).filter((i) => isUnlocked('pose', i, earned)) : [];
      // Mostly the plain pose in these clothes, or any of them if it's the
      // clothes that are being kept.
      let match = matching[0] ?? 0;
      if (matching.length > 0 && keep.has('outfit')) match = oneOf(matching);
      const other = pick('pose', 1);
      const worn = AvatarLook.outfitWornBy(other);
      const allowed =
        !keep.has('outfit') &&
        isUnlocked('outfit', worn, earned) &&
        styleAllows(style, 'outfit', worn);
      pose = allowed && random.nextInt(5) === 0 ? other : match;
    }
    outfit = AvatarLook.outfitWornBy(pose) || outfit;

    const head = pick('head');
    let facialHair = pickOptional('facialHair');
    // Players can pair these, but a shuffle shouldn't.
    if (!keep.has('facialHair') && isHijab(head)) facialHair = 0;

    // Shuffles once drew a pen colour too. Its turn is still taken, so a seed
    // gives the same look as before, in black.
    const pickInk = () => {
      const picked = pick('ink');
      return keep.has('ink') ? picked : 0;
    };

    let look = new AvatarLook({
      head,
      facialHair,
      outfit,
      pose,
      face: pick('face'),
      accessory: pickOptional('accessory'),
      skin: pick('skin'),
      ink: pickInk(),
      background: pick('background'),
      pattern: pick('pattern'),
    });

    // Hair shows at every size an avatar is drawn at, so that's what changes
    // when nothing else gives the look its style.
    const inStyle = (['head', 'facialHair', 'outfit'] as const).some((part) =>
      styleOwns(style, part, look.optionFor(part)),
    );
    if (style !== 'any' && !keep.has('head') && !inStyle) {
      const own = range(0, optionCount('head')).filter((i) => styleOwns(style, 'head', i));
      look = look.copyWith({ head: oneOf(own) });
    }
    return unclashed(look, random, keep, style);
  }

  /** Whether two of the parts draw badly together. A shuffle avoids those. */
  get clashes(): boolean {
    return clashRules.some((clash) => clashBetween(this, clash));
  }
}

// ── Clashes ───────────────────────────────────────────────────────────────────

type Clash = readonly [AvatarPart, readonly string[], AvatarPart, readonly string[]];

/** Pairs that draw badly together. The second part of each is an optional one. */
export const clashRules: readonly Clash[] = [
  [
    'head',
    ['hijab', 'teal_hijab', 'cream_hijab', 'elder_scarf'],
    'accessory',
    ['gold_hoops', 'beads_and_hoops', 'earbuds', 'beaded_earrings', 'ear_flower', 'ear_cuffs'],
  ],
  [
    'head',
    [
      'straw_hat',
      'sun_hat',
      'chef_hat',
      'hard_hat',
      'graduation_cap',
      'chief_crown',
      'bucket_hat',
      'gele',
      'high_duku',
    ],
    'accessory',
    ['headphones'],
  ],
  [
    'face',
    ['kiss', 'whistling', 'pout'],
    'facialHair',
    ['moustache', 'handlebar', 'grey_moustache', 'boxed_beard'],
  ],
];

function clashBetween(look: AvatarLook, [a, names, b, others]: Clash): boolean {
  const nameOf = (part: AvatarPart) => atomAt(part, look.optionFor(part))?.name ?? '';
  return names.includes(nameOf(a)) && others.includes(nameOf(b));
}

/**
 * Drops or changes a part in each clash, never one in `keep`. The optional
 * part goes, unless it's what gives the look its style: then the other part
 * changes.
 */
function unclashed(
  look: AvatarLook,
  random: RandomSource,
  keep: ReadonlySet<AvatarPart>,
  style: AvatarStyle,
): AvatarLook {
  for (const clash of clashRules) {
    if (!clashBetween(look, clash)) continue;
    const [a, , b] = clash;
    const change =
      keep.has(a) || (!keep.has(b) && !styleOwns(style, b, look.optionFor(b))) ? b : a;
    if (keep.has(change)) continue;
    if (change === b) {
      look = look.withPart(b, 0);
      continue;
    }
    // Another option that fits, from the style if this one was.
    const current = look;
    const styled = styleOwns(style, a, look.optionFor(a));
    const others = range(0, optionCount(a)).filter(
      (i) =>
        styleAllows(style, a, i) &&
        (!styled || styleOwns(style, a, i)) &&
        !(a === 'head' && current.facialHair !== 0 && isHijab(i)) &&
        !clashBetween(current.withPart(a, i), clash),
    );
    if (others.length > 0) {
      look = look.withPart(a, others[random.nextInt(others.length)]!);
    } else if (!keep.has(b)) {
      look = look.withPart(b, 0);
    }
  }
  return look;
}
