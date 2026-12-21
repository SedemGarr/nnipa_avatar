import { atomAt, type AvatarPart } from './parts.js';

/**
 * Which items a game locks, and the requirement (e.g. a badge id) that
 * unlocks each one. Outfits and poses go by name, the rest by position.
 */
export interface AvatarUnlockRules {
  outfits?: Readonly<Record<string, number>>;
  poses?: Readonly<Record<string, number>>;
  inks?: Readonly<Record<number, number>>;
  backgrounds?: Readonly<Record<number, number>>;
  patterns?: Readonly<Record<number, number>>;
}

let rules: AvatarUnlockRules = {};

/**
 * Sets what's locked, for every avatar. Call it once at startup, with the
 * same rules as your Flutter app if you have one: outfits and poses "picked
 * for you" only come from free items, so the rules change what those show.
 */
export function configureUnlocks(newRules: AvatarUnlockRules): void {
  rules = newRules;
}

const badgeIn = (badges: Readonly<Record<string, number>> | undefined, key: string | number) =>
  badges?.[key] ?? null;

/** The requirement for option `i` of `part`, or null if it's free. */
export function badgeFor(part: AvatarPart, i: number): number | null {
  switch (part) {
    case 'outfit':
    case 'pose': {
      const atom = atomAt(part, i);
      return atom && badgeIn(part === 'outfit' ? rules.outfits : rules.poses, atom.name);
    }
    case 'ink':
      return badgeIn(rules.inks, i);
    case 'background':
      return badgeIn(rules.backgrounds, i);
    case 'pattern':
      return badgeIn(rules.patterns, i);
    default:
      return null;
  }
}

/** Whether option `i` of `part` is free, or its badge has been `earned`. */
export function isUnlocked(part: AvatarPart, i: number, earned: ReadonlySet<number>): boolean {
  const badge = badgeFor(part, i);
  return badge === null || earned.has(badge);
}
