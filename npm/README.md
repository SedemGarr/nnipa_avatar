# nnipa-avatar

Customisable, Ghana-inspired avatars as SVG. *Nnipa* is Twi for "people". Built by Wayyy Out Games.

![A mix of shuffled avatars in traditional and modern looks](https://raw.githubusercontent.com/SedemGarr/nnipa_avatar/main/doc/preview.png)

- 76 heads, 42 faces, 21 kinds of facial hair, 37 accessories, 62 outfits and 60 poses, with 8 skin tones and 6 pen colours.
- An avatar is saved as a short code, such as `n1AgEBAQECAgEBAQ`.
- Works in browsers and Node, with any framework or none. No dependencies.
- Codes are shared with the [nnipa_avatar](https://github.com/SedemGarr/nnipa_avatar) Flutter package: the same code draws the same avatar in both.

## Use

```sh
npm install nnipa-avatar
```

```js
import { AvatarLook, stickerSvg, cardSvg } from 'nnipa-avatar';

const avatar = new AvatarLook().shuffled().code; // save this

element.innerHTML = await stickerSvg(avatar, { size: 96, title: "Ama's avatar" });
```

Any string works as a code. One that isn't a code, such as a username, gives an avatar of its own:

```js
await cardSvg('ama', { width: 200 });
```

It's the same every time, until a new version adds parts to pick from. To keep it for good, save `AvatarLook.parse('ama').code`.

| Function | Draws |
|---|---|
| `stickerSvg(avatar, { size, theme })` | A round sticker: head and shoulders on a background |
| `cardSvg(avatar, { width, theme })` | The whole avatar in its pose, on a card |
| `bustSvg(avatar, { size })` | Head and shoulders in a square, with no background |
| `figureSvg(avatar, { height })` | The whole avatar in its pose, with no background |

`avatar` is a code or an `AvatarLook`. All four also take:

- `mood`: a passing expression, one of `neutral`, `happy`, `laughing`, `sad`, `shocked`, `smug`, `thinking` or `blink`.
- `title`: what screen readers say. Without one the picture is decorative and hidden from them.

`title` is escaped and sizes and colours are checked, so the result is safe to use as HTML.

### With React

```jsx
import { useEffect, useState } from 'react';
import { stickerSvg, svgDataUrl } from 'nnipa-avatar';

function Avatar({ code, size = 64, alt = '' }) {
  const [src, setSrc] = useState();
  useEffect(() => {
    let current = true;
    stickerSvg(code, { size }).then((svg) => current && setSrc(svgDataUrl(svg)));
    return () => { current = false; };
  }, [code, size]);
  return <img src={src} width={size} height={size} alt={alt} />;
}
```

### Without waiting

The functions above load only the art each avatar needs, so they return promises. On a server, or where size doesn't matter, `nnipa-avatar/sync` has the same functions without the promises. It includes all the art: about 1.9 MB, or 170 KB gzipped.

```js
import { stickerSvg } from 'nnipa-avatar/sync';

const svg = stickerSvg(avatar);
```

## Changing a look

An `AvatarLook` never changes; these return a new one.

```js
const look = AvatarLook.parse(avatar);

look.withPart('head', 6);
look.shuffled({ keep: ['skin', 'head'], style: 'feminine' });
```

- `withPart` sets a part as if a player chose it. The outfit and pose share one set of clothes, so choosing either brings the other along.
- `shuffled` takes parts to `keep`, a `style` (`any`, `feminine` or `masculine`) and a `random` source. `new SeededRandom(seed)` gives the same look for a seed every time, here and in Flutter.
- `optionCount(part)` and `atomAt(part, i)` list what there is to choose from, for building an editor. The parts are in `avatarParts`.
- `AvatarLook.isCode(text)` says whether a string is a code, and `AvatarLook.from(saved)` reads whatever was stored, `null` included.

## Colours

```js
await stickerSvg(avatar, {
  theme: {
    card: '#ffffff',
    ink: '#1a1a1a',
    backgrounds: ['#ffd166', '#06d6a0', '#118ab2', '#ef476f', '#ffffff'],
    classicBackground: (seed) => '#eeeeee',
  },
});
```

Colours are `#rgb` or `#rrggbb`. The defaults match a Flutter app with no theme of its own. If yours has a `NnipaTheme`, use the same colours here.

## Locked items

`configureUnlocks` says which items need a badge, and `shuffled({ earnedBadges })` leaves out the ones a player hasn't earned. Use the same rules as your Flutter app: outfits and poses "picked for you" only come from free items, so different rules can show different clothes for the same code.

## Not here yet

The Flutter package's movement, blinking, crown and sparkle props, and avatar editor.

## Credits

The kente, wax print and fugu patterns are generic designs in the style of each cloth. They don't copy, and shouldn't be labelled as, any named pattern.

Some code is adapted from [open_peeps](https://pub.dev/packages/open_peeps) by Jens Horstmann (MIT). See LICENSE and NOTICE. No Open Peeps artwork is included.
