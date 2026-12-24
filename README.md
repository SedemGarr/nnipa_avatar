# nnipa_avatar

Customisable, Ghana-inspired avatars for Flutter games. *Nnipa* is Twi for "people". Built by Wayyy Out Games.

> Saved codes are stable: new parts only ever go at the end of their lists, so a stored look keeps meaning the same thing. See [Codes](#codes).

- **`AvatarLook`**: head, face, facial hair, accessory, skin, pen colour, outfit, pose, background and pattern, saved as a short versioned string (see [Codes](#codes)).
- **Widgets**: `NnipaSticker` (round head and shoulders), `NnipaCard` (full body), `NnipaFigure` / `NnipaBust` / `NnipaPortrait` to build your own frames, and `NnipaAvatar` (head only).
- **Helpers**: `NnipaCutout` (a die-cut outline for dark backgrounds) and `NnipaCapture` (save an avatar as a PNG), plus screen reader labels.
- **`NnipaStudio`**: the full editor with shuffle, undo, keep-when-shuffling, saved looks and locked items.

![A mix of shuffled avatars in traditional and modern looks](doc/preview.png)

## What's in it

| Part | Count | For example |
|---|---|---|
| Heads | 76 | Fades, afros, locs, cornrows, box, Fulani and knotless braids, wigs, dukus, gele, hijabs, kufi, chief's crown, snapback, graduation cap, grey hair |
| Faces | 42 | Smiles, side eye, heart eyes, gap tooth, glam, wise, shy, dizzy, braces, face marks |
| Facial hair | 21 | Beards (boxed, braided, patchy), goatee, stubble, moustaches, mutton chops, grey |
| Accessories | 37 | Krobo beads, gold collar, cowries, sunglasses, aviators, monocle, headphones, kente scarf, tasbih, tie |
| Outfits | 62 | Kente, fugu, kaba, kaftan, boubou, Ankara shirt, bomber and blazer, hoodie, jerseys, denim, blazer, plaid, tie-dye, rain jacket, school, nurse, chef, judge's robe, slip, tennis, denim and tiered dresses |
| Poses | 60 | Every outfit full length, plus azonto, drumming, reading, orange seller, trophy, wheelchair, and props: a selfie, clippers, a fan of cedi notes, a cracked phone, a pointer |

The close-up and the full body always wear the same clothes. A pose named after an outfit wears that one, the others (azonto, trophy, reading and so on) wear an outfit too, and picking either in the studio sets the other. The wheelchair is drawn in every outfit, so changing clothes keeps it.

The kente, wax print and fugu patterns are generic designs in the style of each cloth. They don't copy, and shouldn't be labelled as, any named pattern.

## Use

```sh
flutter pub add nnipa_avatar
```

```dart
import 'package:nnipa_avatar/nnipa_avatar.dart';

final avatar = const AvatarLook(head: 0, face: 0, facialHair: 0, accessory: 0)
    .shuffled(Random())
    .code;

NnipaSticker(avatar: avatar, size: 48, animate: true);
NnipaCard(avatar: avatar, width: 160);

showNnipaStudio(
  context: context,
  studio: NnipaStudio(
    initial: avatar,
    onClose: (code) => saveAvatar(code),
  ),
);
```

Cards are still pictures unless you give them a move. Moves stop with their tickers, and with animations disabled on the device nothing moves.

| `AvatarMove` | What it does |
|---|---|
| `still` | Nothing; the default |
| `idle` | Breathes, blinks and sometimes smiles |
| `hop` | Hops three times, then `idle` |
| `droop` | Head down, and stays there |
| `dance` | Ten seconds of one of three dances, always the same one for the same avatar, then `idle`. Seated poses groove in their seats and wheelchairs roll |

```dart
NnipaCard(avatar: avatar, mood: AvatarMood.laughing, move: AvatarMove.dance);
```

To steer a shuffle, pass `style: AvatarStyle.feminine` or `.masculine` to `shuffled`, or `shuffleStyle` to the studio. It only affects shuffling: nothing is locked, and the style isn't saved in the code. Most parts belong to both; the ones that don't are listed in `lib/src/avatar_style.dart`.

Colours come from the `ColorScheme` unless you add a `NnipaTheme` to `ThemeData.extensions`. To lock items behind badges, call `AvatarUnlocks.configure(...)` once at startup and pass the studio `earned`.

## On the web

[`npm/`](https://github.com/SedemGarr/nnipa_avatar/tree/main/npm) is the same avatars as an npm package, drawn as SVG. A code draws the same avatar in both.

## Adding art

1. Draw the SVG on the shared template:

   | Part | Canvas | Position |
   |---|---|---|
   | Head, face, facial hair, accessory | 600x600 | Face centred on x = 300, crown near y = 150, chin at y = 450 |
   | Body (bust) | 800x640 | Neck centred, starting at the top edge |
   | Pose | Any, e.g. 1000x1300 | Neck centred, starting at the top edge |

   Everything is drawn at the same scale, so any head fits any body.
2. Use pure white `#FFFFFF` for skin and pure black `#000000` for lines and hair: players recolour those. Every other colour stays as drawn, so use an off-white such as `#FAFAFA` for white cloth. On faces, facial hair and accessories, white stays white (eyes, teeth).
3. Save it in `assets/nnipa/<part>/` with a `snake_case` name.
4. Add it to the **end** of its list in `lib/src/atoms/`. Once codes are being stored, never reorder or remove items.
   Give an outfit and its full-length pose the same name, and draw it in the wheelchair too (`tool/draw_chair.py`). A pose in an outfit of another name goes in `_wearing` in `avatar_look.dart`. An outfit can also go without a pose of its own: draw it standing under its own name in `pose/standing/` (`figure()` does) and it is shown there when the pose is picked for you.
5. Run `flutter test --update-goldens test/npm_fixtures_test.dart`, which tells the npm package about the new part.
6. Run `flutter test`, which checks that the lists, files and canvas sizes agree, and `npm test` in `npm/`. Release both packages together, so codes with the new part draw the same everywhere.

The current art is generated: `python tool/draw_chair.py .` redraws all of it, overwriting any edits made to those SVGs by hand. Change the scripts in `tool/`, or stop running them for parts you take over.

Adding outfits or poses can change what "Pick for me" shows for existing avatars, because it chooses from whatever is free. To add one without changing any existing look, list it in `AvatarLook.notShuffled`: shuffles and "Pick for me" then never draw it (the judge's robe, the modern dresses and the prop poses are).

Shuffles avoid parts that draw badly together, such as earrings on a hijab or headphones over a gele. Players can still pick them. The pairs are in `_clashes` in `avatar_look.dart`: add one when new art clashes, and `flutter test` checks that every name in it exists.

## Codes

A look is saved as a short string, `AvatarLook.code`, such as `n1AgEBAQECAgEBAQ`: `n`, the format's version, then each part as a number in base64url (unsigned LEB128). Store it as it is, and read it back with `AvatarLook.parse`.

- Parts have no upper limit, so lists can grow as far as you like.
- Trailing parts left at 0 are left out. A reader takes a missing part as 0 and skips parts it doesn't know, so new kinds of choice go on the end without a new version. Only a change that older readers would misread needs a new version.
- `parse` never throws. A part an older app doesn't have yet (from a newer one) shows its first option or none, and anything that isn't a code gives a look of its own that's the same every time. `AvatarLook.isCode` says whether a string is one.
- `AvatarLook.from` reads whatever was stored, null included, and gives a look for anything that isn't a code.
- Codes are at most 64 characters (`AvatarLook.maxCodeLength`); today's are under 25.

## Credits

Some code is adapted from [open_peeps](https://pub.dev/packages/open_peeps) by Jens Horstmann (MIT). See [LICENSE](LICENSE) and [NOTICE](NOTICE). No Open Peeps artwork is included.
