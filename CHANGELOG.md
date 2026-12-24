## 0.1.5

- Short sleeves fit the arm they're on. They no longer show skin at the shoulder or hang off a raised arm, in every short-sleeved pose, sitting, standing and in the wheelchair.
- The `cedi_fan` pose has redrawn arms, with a hand on the hip.
- Only the drawings change: every saved code and every seed gives the same look as before.

## 0.1.4

- Four modern dresses: a satin slip (`slip_dress`), a pleated tennis dress (`tennis_dress`), a denim pinafore over a striped tee (`denim_dress`) and a tiered one with puffed sleeves (`tiered_dress`). Each comes full length and in the wheelchair. Like the judge's robe, they are only ever picked on purpose, so every saved code and every seed gives the same look as before.

## 0.1.3

- A judge's robe (`judge_robe`): black, with the white collar and bands of Ghana's courts. Standing, it raises a gavel; it comes in the wheelchair too. It's a costume: shuffles and "Pick for me" never draw it (`AvatarLook.notShuffled`), so every saved code and every seed gives the same look as before.
- Five standing poses with props, also costumes that are never shuffled: `selfie` (Ankara bomber, phone up), `clippers` (leather jacket), `cedi_fan` (yellow jersey, a fan of cedi notes), `cracked_phone` (hoodie) and `pointer` (purple kaba, a teacher's pointer).

## 0.1.2

- Shuffled avatars are always drawn in black, unless the pen colour is kept. Players can still choose another, and a seed gives the same avatar as before apart from the pen.

## 0.1.1

- Fixed `AvatarLook.from` throwing on the web for numbers saved by open_peeps_avatar.

## 0.1.0

- First release: customisable, Ghana-inspired avatars for Flutter games.
- 233 traditional and modern Ghanaian parts (76 heads, 42 faces, 21 kinds of facial hair, 37 accessories and 57 outfits) and 54 poses. Every outfit comes full length and in a wheelchair, and the close-up and full body always wear the same clothes.
- `AvatarLook`: a look is saved as a short versioned string (`code`, `parse`, `from`, `isCode`). Parts have no limit on their options, new kinds of choice can be added without a new version, and reading never throws.
- Widgets: `NnipaSticker`, `NnipaCard`, `NnipaFigure`, `NnipaBust`, `NnipaPortrait`, `NnipaAvatar`, `NnipaCutout` and `NnipaCapture`, and `NnipaStudio`, a themeable editor with shuffle, undo, saved looks and unlockable items.
- Movement: `NnipaCard(move:)` and `NnipaMover` breathe, blink, smile, hop, droop and dance (`AvatarMove`), and stand still when the device turns animations off.
- `AvatarStyle`: shuffles can lean feminine or masculine. Any part can still be chosen with any other.
- Shuffles avoid parts that draw badly together (`AvatarLook.clashes`), and leave most looks without facial hair or an accessory.
