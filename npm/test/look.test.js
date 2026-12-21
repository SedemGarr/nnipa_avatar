// Checks the port against what the Flutter package does, as recorded in
// fixtures.json by its test/npm_fixtures_test.dart.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { test } from 'node:test';

import { AvatarLook, configureUnlocks, optionCount, SeededRandom } from 'nnipa-avatar';
import { clashRules } from '../dist/look.js';
import { atomAt } from '../dist/parts.js';
import { backgroundColor, defaultTheme, inkOn } from '../dist/theme.js';

const fixtures = JSON.parse(readFileSync(new URL('fixtures.json', import.meta.url), 'utf8'));

const path = (atom) => `${atom.directory}/${atom.name}`;

/** The same summary of a look the fixtures have. */
const summary = (look) => ({
  code: look.code,
  fields: [
    look.head,
    look.face,
    look.facialHair,
    look.accessory,
    look.skin,
    look.ink,
    look.outfit,
    look.pose,
    look.background,
    look.pattern,
  ],
  outfit: path(look.outfitAtom),
  pose: path(look.poseAtom),
  worn: look.wornOutfit,
  seed: look.seed,
  peep: look.peepCode,
  clashes: look.clashes,
});

test('SeededRandom gives the numbers Dart does', () => {
  for (const { seed, ints, doubles } of fixtures.random) {
    const random = new SeededRandom(seed);
    for (const [max, value] of ints) assert.equal(random.nextInt(max), value);
    for (const value of doubles) assert.equal(random.nextDouble(), value);
  }
});

test('any string reads as the same look', () => {
  for (const { string, isCode, code } of fixtures.parse) {
    assert.equal(AvatarLook.isCode(string), isCode, JSON.stringify(string));
    assert.equal(AvatarLook.parse(string).code, code, JSON.stringify(string));
  }
});

test('saved numbers read as the same look', () => {
  for (const { number, code } of fixtures.from) {
    assert.equal(AvatarLook.from(number).code, code, String(number));
  }
});

test('anything else reads as the first look', () => {
  for (const saved of [null, undefined, NaN, Infinity, {}, [], true]) {
    assert.equal(AvatarLook.from(saved).code, 'n1');
  }
});

test('a seed shuffles the same look, drawn with the same art', () => {
  for (const { style, seed, look } of fixtures.shuffles) {
    const shuffled = new AvatarLook().shuffled({ random: new SeededRandom(seed), style });
    assert.deepEqual(summary(shuffled), look, `${style} ${seed}`);
    assert.deepEqual(summary(AvatarLook.parse(look.code)), look);
  }
});

test('shuffles keep the same parts', () => {
  for (const { part, style, seed, from, code } of fixtures.keeps) {
    const random = new SeededRandom(seed);
    const look = AvatarLook.parse(from).shuffled({ random, keep: [part], style });
    assert.equal(look.code, code, `${part} ${style} ${seed}`);
  }
});

test('choosing an outfit or pose brings the other along', () => {
  for (const { part, i, from, look } of fixtures.withPart) {
    assert.deepEqual(summary(AvatarLook.parse(from).withPart(part, i)), look, `${part} ${i}`);
  }
});

test('locked items are left out the same way', () => {
  // Matches `_rules` in test/npm_fixtures_test.dart.
  configureUnlocks({
    outfits: { tee: 1, fugu: 2, kaba: 1 },
    poses: { standing: 1, azonto: 2 },
    inks: { 2: 1 },
    backgrounds: { 3: 2 },
    patterns: { 1: 1 },
  });
  try {
    for (const { seed, earned, look, picked } of fixtures.locked) {
      const random = new SeededRandom(seed);
      const shuffled = new AvatarLook().shuffled({ random, earnedBadges: earned });
      assert.deepEqual(summary(shuffled), look, `seed ${seed}`);
      const chosen = new AvatarLook({ head: seed, face: seed % 42, facialHair: seed % 20 });
      assert.deepEqual(summary(chosen), picked, `picked ${seed}`);
    }
  } finally {
    configureUnlocks({});
  }
});

test('the same parts clash', () => {
  const parts = clashRules.flatMap(([a, names, b, others]) => [
    ...names.map((name) => [a, name]),
    ...others.map((name) => [b, name]),
  ]);
  assert.deepEqual(parts, fixtures.clashParts);
});

test('classic backgrounds and the ink on them are the same colours', () => {
  for (const [seed, color, ink] of fixtures.classic) {
    assert.equal(backgroundColor(defaultTheme, 0, seed), color, `seed ${seed}`);
    assert.equal(inkOn(color), ink);
  }
});

test('Math.random shuffles are always valid codes', () => {
  for (let i = 0; i < 500; i++) {
    const look = new AvatarLook().shuffled();
    assert.ok(look.equals(AvatarLook.parse(look.code)));
    assert.equal(look.clashes, false);
  }
});

test('options a part does not have are refused', () => {
  for (const head of [-1, 1.5, NaN, optionCount('head'), '1']) {
    assert.throws(() => new AvatarLook({ head }), RangeError);
  }
  assert.throws(() => new AvatarLook().withPart('skin', 99), RangeError);
  assert.equal(atomAt('head', 0).name, 'bald');
});

test('looks go into JSON and strings as their code', () => {
  const look = AvatarLook.parse('n1AgEBAQECAgEBAQ');
  assert.equal(JSON.stringify({ look }), '{"look":"n1AgEBAQECAgEBAQ"}');
  assert.equal(`${look}`, 'n1AgEBAQECAgEBAQ');
});
