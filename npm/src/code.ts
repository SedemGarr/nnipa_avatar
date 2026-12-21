// Reading and writing codes: "n", the format's version, then the parts as
// unsigned LEB128 numbers in base64url. See "Codes" in the Flutter package's
// README.

const PREFIX = 'n1';
const ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_';

/** The longest code that's read; anything longer is not a look. */
export const maxCodeLength = 64;

export function writeCode(fields: readonly number[]): string {
  let n = fields.length;
  while (n > 0 && fields[n - 1] === 0) n--;
  const bytes: number[] = [];
  for (let v of fields.slice(0, n)) {
    for (; v >= 0x80; v = Math.floor(v / 0x80)) bytes.push((v % 0x80) + 0x80);
    bytes.push(v);
  }
  let text = PREFIX;
  for (let i = 0; i < bytes.length; i += 3) {
    const [a = 0, b = 0, c = 0] = bytes.slice(i, i + 3);
    const bits = (a << 16) | (b << 8) | c;
    const digits = Math.min(3, bytes.length - i) + 1;
    for (let j = 0; j < digits; j++) text += ALPHABET[(bits >> (18 - 6 * j)) & 63];
  }
  return text;
}

/** The bytes in a base64 string, as strict as Dart's decoder; null if it isn't one. */
function decode(body: string): number[] | null {
  const padded = body.padEnd(Math.ceil(body.length / 4) * 4, '=');
  // Dart takes both alphabets, and padding that's been URL-encoded.
  const match = /^([A-Za-z0-9+/_-]*)((?:=|%3[Dd])*)$/.exec(padded);
  if (!match || match[0].length !== padded.length) return null;
  const digits = match[1]!.replaceAll('+', '-').replaceAll('/', '_');
  const padding = match[2]!.replace(/%3d/gi, '=').length;
  const leftOver = digits.length % 4;
  if (leftOver === 1 || padding !== (4 - leftOver) % 4) return null;

  const bytes: number[] = [];
  let bits = 0;
  let count = 0;
  for (const digit of digits) {
    bits = (bits << 6) | ALPHABET.indexOf(digit);
    count += 6;
    if (count >= 8) {
      count -= 8;
      bytes.push(bits >> count);
      bits &= (1 << count) - 1;
    }
  }
  return bits === 0 ? bytes : null;
}

/** The numbers in `code`, or null if it isn't one this version can read. */
export function readCode(code: string): number[] | null {
  if (code.length > maxCodeLength || !code.startsWith(PREFIX)) return null;
  const bytes = decode(code.slice(PREFIX.length));
  if (!bytes) return null;
  const fields: number[] = [];
  let v = 0;
  let scale = 1;
  for (const b of bytes) {
    v += (b % 0x80) * scale;
    if (b < 0x80) {
      fields.push(v);
      v = 0;
      scale = 1;
    } else {
      scale *= 0x80;
      // No part has anywhere near 2^28 options.
      if (scale > 0x10000000) return null;
    }
  }
  // Otherwise a number was cut off part way.
  return scale === 1 ? fields : null;
}
