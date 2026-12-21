import assert from 'node:assert/strict';
import { test } from 'node:test';

import * as lazy from 'nnipa-avatar';
import * as sync from 'nnipa-avatar/sync';
import { all } from '../dist/art/all.js';

const { AvatarLook, atomAt, optionCount, SeededRandom } = lazy;

const code = 'n1AgEBAQECAgEBAQ';
const pictures = ['stickerSvg', 'cardSvg', 'bustSvg', 'figureSvg'];
const moods = ['neutral', 'happy', 'laughing', 'sad', 'shocked', 'smug', 'thinking', 'blink'];

/** Throws unless every tag in `svg` is closed, in order. */
function assertWellFormed(svg) {
  const open = [];
  for (const [, close, name, selfClosing] of svg.matchAll(/<(\/?)([a-zA-Z]+)[^<>]*?(\/?)>/g)) {
    if (close) assert.equal(open.pop(), name);
    else if (!selfClosing) open.push(name);
  }
  assert.deepEqual(open, []);
  assert.doesNotMatch(svg, /NaN|undefined|null|Infinity/);
}

test('every option has its art, and every piece of art is used', () => {
  const used = new Set();
  const use = (atom) => {
    const path = `${atom.directory}/${atom.name}`;
    assert.ok(path in all, `no art for ${path}`);
    used.add(path);
  };
  for (const part of ['head', 'face', 'facialHair', 'accessory']) {
    for (let i = 0; i < optionCount(part); i++) {
      if (atomAt(part, i).name !== 'none') use(atomAt(part, i));
    }
  }
  const poses = Array.from({ length: optionCount('pose') }, (_, i) => i);
  const wheelchair = poses.find((i) => atomAt('pose', i)?.name === 'wheelchair');
  for (let outfit = 1; outfit < optionCount('outfit'); outfit++) {
    const look = new AvatarLook({ outfit });
    use(look.outfitAtom);
    use(look.poseAtom);
    use(new AvatarLook({ outfit, pose: wheelchair }).poseAtom);
  }
  for (const pose of poses.slice(1)) use(atomAt('pose', pose));
  assert.deepEqual(Object.keys(all).filter((path) => !used.has(path)), []);
});

test('both entry points draw the same, well-formed pictures', async () => {
  for (let seed = 0; seed < 60; seed++) {
    const look = new AvatarLook().shuffled({ random: new SeededRandom(seed) });
    const options = { mood: moods[seed % moods.length], title: 'An avatar' };
    for (const picture of pictures) {
      const svg = sync[picture](look, options);
      assertWellFormed(svg);
      assert.equal(await lazy[picture](look.code, options), svg);
    }
  }
});

test('skin and ink are recoloured, and eyes and teeth stay white', () => {
  const look = new AvatarLook({ skin: 2, ink: 1 });
  const svg = sync.bustSvg(look);
  assert.ok(svg.includes(look.skinColor));
  assert.ok(svg.includes(look.inkColor));
  assert.ok(!svg.includes('#000000'));
  const faces = Array.from({ length: optionCount('face') }, (_, face) => face);
  assert.ok(faces.some((face) => sync.bustSvg(look.copyWith({ face })).includes('#FFFFFF')));
});

test('ids point somewhere, and one id always means one shape', () => {
  const shapes = new Map();
  for (let seed = 0; seed < 150; seed++) {
    const look = new AvatarLook().shuffled({ random: new SeededRandom(seed) });
    for (const svg of [
      sync.stickerSvg(look, { size: 32 + (seed % 3) }),
      sync.cardSvg(look, { width: 100.5 + (seed % 3) }),
    ]) {
      const ids = new Set();
      for (const [shape, id] of svg.matchAll(/<clipPath id="([^"]+)">.*?<\/clipPath>/g)) {
        ids.add(id);
        assert.equal(shapes.get(id) ?? shape, shape, id);
        shapes.set(id, shape);
      }
      for (const [, id] of svg.matchAll(/url\(#([^)]+)\)/g)) assert.ok(ids.has(id), id);
    }
  }
});

test('a title is read out, and cannot break out of the SVG', () => {
  const svg = sync.stickerSvg(code, { title: '"><script>alert(1)</script>&' });
  assertWellFormed(svg);
  assert.ok(!svg.includes('<script'));
  assert.ok(svg.includes('role="img"'));
  assert.ok(sync.stickerSvg(code).includes('aria-hidden="true"'));
});

test('sizes and colours that are not are refused', async () => {
  for (const size of [0, -1, NaN, Infinity, 3, '64" onload="x']) {
    assert.throws(() => sync.stickerSvg(code, { size }), RangeError);
    await assert.rejects(lazy.stickerSvg(code, { size }), RangeError);
  }
  assert.throws(() => sync.cardSvg(code, { width: 5 }), RangeError);
  for (const card of ['red', '#12', '#fff"/><script>']) {
    assert.throws(() => sync.stickerSvg(code, { theme: { card } }), TypeError);
  }
});

test('a theme changes the colours', () => {
  const look = AvatarLook.parse(code).withPart('background', 1);
  const svg = sync.stickerSvg(look, { theme: { card: '#ABC', backgrounds: ['#123456'] } });
  assert.ok(svg.includes('#aabbcc'));
  assert.ok(svg.includes('#123456'));
  const classic = sync.stickerSvg(look.withPart('background', 0), {
    theme: { classicBackground: (seed) => (seed === look.seed ? '#010203' : '#000') },
  });
  assert.ok(classic.includes('#010203'));
});

test('a data URL holds the whole picture', () => {
  const svg = sync.stickerSvg(code, { title: 'Ama’s 👋' });
  const url = lazy.svgDataUrl(svg);
  assert.equal(decodeURIComponent(url.slice(url.indexOf(',') + 1)), svg);
});
