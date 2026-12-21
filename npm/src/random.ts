/** A source of random numbers for `AvatarLook.shuffled`. */
export interface RandomSource {
  /** A whole number from 0 up to, but not including, `max`. */
  nextInt(max: number): number;
}

/** `Math.random`, as a {@link RandomSource}. */
export const mathRandom: RandomSource = {
  nextInt: (max) => Math.floor(Math.random() * max),
};

const MASK32 = 0xffffffffn;
const MASK64 = 0xffffffffffffffffn;

/**
 * The generator behind Dart's `Random(seed)`: the same seed gives the same
 * numbers, so looks and colours picked from a seed match the Flutter package.
 */
export class SeededRandom implements RandomSource {
  private state: bigint;

  /** @param seed A whole number. */
  constructor(seed: number) {
    // Thomas Wang's 64-bit mix.
    let n = BigInt.asUintN(64, BigInt(seed));
    n = ((n ^ MASK64) + (n << 21n)) & MASK64;
    n ^= n >> 24n;
    n = (n * 265n) & MASK64;
    n ^= n >> 14n;
    n = (n * 21n) & MASK64;
    n ^= n >> 28n;
    n = (n + (n << 31n)) & MASK64;
    this.state = n === 0n ? 0x5a17n : n;
    for (let i = 0; i < 4; i++) this.next();
  }

  private next(): number {
    this.state = (0xffffda61n * (this.state & MASK32) + (this.state >> 32n)) & MASK64;
    return Number(this.state & MASK32);
  }

  nextInt(max: number): number {
    if (!Number.isInteger(max) || max < 1 || max > 2 ** 32) {
      throw new RangeError(`max must be a whole number from 1 to 2^32, not ${max}`);
    }
    for (;;) {
      const n = this.next();
      const result = n % max;
      // Draws again from the uneven end of the range, so none is favoured.
      if (n - result + max <= 2 ** 32) return result;
    }
  }

  /** A number from 0 up to, but not including, 1. */
  nextDouble(): number {
    const high = this.nextInt(2 ** 26);
    return (high * 2 ** 27 + this.nextInt(2 ** 27)) / 2 ** 53;
  }
}
