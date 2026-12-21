import 'dart:convert';
import 'dart:io';
import 'dart:math';

import 'package:flutter_test/flutter_test.dart';
import 'package:nnipa_avatar/nnipa_avatar.dart';

const _base = AvatarLook(head: 0, face: 0, facialHair: 0, accessory: 0);
final _most = AvatarLook(
  head: Head.atoms.length - 1,
  face: Face.atoms.length - 1,
  facialHair: FacialHair.atoms.length - 1,
  accessory: Accessories.atoms.length - 1,
  skin: AvatarLook.skinTones.length - 1,
  ink: AvatarLook.inks.length - 1,
  outfit: Body.atoms.length,
  pose: Pose.atoms.length,
  background: AvatarLook.backgrounds - 1,
  pattern: AvatarLook.patterns - 1,
);

/// A code for [fields], written out independently of the package.
String _code(List<int> fields) {
  final bytes = <int>[];
  for (var v in fields) {
    for (; v >= 128; v ~/= 128) {
      bytes.add(v % 128 + 128);
    }
    bytes.add(v);
  }
  return 'n1${base64Url.encode(bytes).replaceAll('=', '')}';
}

void main() {
  test('the code format is pinned: saved avatars depend on it', () {
    // "n", version 1, then each part as a LEB128 number in base64url, with
    // trailing zeros left off.
    expect(_base.code, 'n1');
    expect(_base.copyWith(head: 1).code, 'n1AQ');
    expect(_base.copyWith(face: 1).code, 'n1AAE');
    expect(_base.copyWith(pattern: 1).code, 'n1AAAAAAAAAAAAAQ');
    expect(_code([200]), 'n1yAE');
    expect(AvatarLook.parse('n1yAE').head, 0, reason: 'no head 200 (yet)');
    expect(
      AvatarLook.parse('n1SykVJQcFOTYFAw'),
      const AvatarLook(
        head: 75,
        face: 41,
        facialHair: 21,
        accessory: 37,
        skin: 7,
        ink: 5,
        outfit: 57,
        pose: 54,
        background: 5,
        pattern: 3,
      ),
    );
  });

  test('codes round-trip, and stay short', () {
    for (var i = 0; i < 300; i++) {
      final look = _base.shuffled(Random(i));
      expect(AvatarLook.parse(look.code), look);
      expect(AvatarLook.isCode(look.code), isTrue);
      expect(look.code.length, lessThanOrEqualTo(24));
    }
    expect(AvatarLook.parse(_most.code), _most);
  });

  test('every choice fits', () {
    for (final part in AvatarPart.values) {
      final last = part.optionCount - 1;
      final code = _base.withPart(part, last).code;
      expect(AvatarLook.parse(code).valueOf(part), last, reason: '$part');
    }
  });

  test('codes from a newer version still read', () {
    // A part added at the end is skipped.
    expect(
      AvatarLook.parse(_code([3, 1, 0, 0, 2, 0, 0, 0, 0, 0, 9])),
      _base.copyWith(head: 3, face: 1, skin: 2),
    );
    // An option this version doesn't have yet falls back to the first.
    expect(
      AvatarLook.parse(_code([3, 999, 1, 5000])),
      _base.copyWith(head: 3, facialHair: 1),
    );
  });

  test('parse never throws, and gives the same look every time', () {
    for (final code in [
      '', 'n', 'n2AQ', 'n1!!', 'n1gICAgICA', 'n1/+', 'hello', '12345', //
      'n1${'A' * 80}', 'N1AQ', 'n1AQ==',
    ]) {
      final look = AvatarLook.parse(code);
      expect(AvatarLook.parse(code), look);
      for (final part in AvatarPart.values) {
        expect(
          look.valueOf(part),
          inInclusiveRange(0, part.optionCount - 1),
          reason: '$code $part',
        );
      }
    }
    expect(AvatarLook.isCode('n2AQ'), isFalse);
    expect(AvatarLook.isCode('n1gICAgICA'), isFalse, reason: 'cut off');
  });

  test('from reads whatever was saved', () {
    expect(AvatarLook.from(null), _base);
    expect(AvatarLook.from(true), _base);
    expect(AvatarLook.from('n1AQ'), _base.copyWith(head: 1));
    // An open_peeps_avatar number, as a double from JSON too.
    expect(AvatarLook.from(202179073), AvatarLook.from(202179073.0));
    expect(AvatarLook.from(202179073), OpenPeeps.look(202179073));
    // A number from before codes were strings.
    expect(AvatarLook.from(OpenPeeps.codes + 1), _base.copyWith(head: 1));
    expect(AvatarLook.from(OpenPeeps.codes + 128), _base.copyWith(face: 1));
    expect(
      AvatarLook.from(OpenPeeps.codes + 562949953421312),
      _base.copyWith(pattern: 1),
    );
  });

  test('the seed ignores the background', () {
    final look = _base.shuffled(Random(1));
    expect(look.copyWith(background: 3, pattern: 2).seed, look.seed);
    expect(_base.copyWith(head: 1).seed, isNot(_base.seed));
  });

  group('open_peeps_avatar codes', () {
    // Encoded by open_peeps_avatar 0.4.0 itself, with what it drew.
    String drawn(int code) {
      final look = AvatarLook.from(code);
      return [
        Head.atoms[look.head].name,
        Face.atoms[look.face].name,
        FacialHair.atoms[look.facialHair].name,
        Accessories.atoms[look.accessory].name,
        look.outfitAtom.name,
        look.poseAtom.directoryName,
        look.skin,
        look.ink,
        look.background,
        look.pattern,
      ].join(' ');
    }

    test('come back as the nearest nnipa', () {
      // Hijab, Smile, Glasses, Hoodie, a standing pose.
      expect(
        drawn(1791770414678018),
        'hijab smile none glasses hoodie pose/standing 6 1 2 1',
      );
      // Afro, Smile Big, Moustache 8, Sunglasses, Tee 2 picked for them, in
      // a wheelchair.
      expect(
        drawn(5362176476253959),
        'afro laugh handlebar sunglasses adinkra_tee pose/wheelchair 2 5 5 3',
      );
      // hat-hip, Very Angry, Moustache 9, Sunglasses 2, Whatever, no skin.
      expect(
        drawn(217085583888392),
        'straw_hat angry grey_moustache sunglasses adinkra_tee pose/standing 0 0 0 0',
      );
      // From before skins: Gray Bun, Eyes Closed, Full, Eyepatch.
      expect(
        drawn(202179073),
        startsWith('grey_bun eyes_closed beard eyepatch'),
      );
    });

    test('every peep part has a nnipa one', () {
      for (var head = 0; head < 46; head++) {
        for (final (face, hair, extra) in [(0, 0, 0), (29, 16, 8)]) {
          final peep = head << 24 | face << 16 | hair << 8 | extra;
          for (final rest in [0, 1249919, 600000]) {
            final look = AvatarLook.from(peep + rest * (1 << 32));
            for (final part in AvatarPart.values) {
              expect(
                look.valueOf(part),
                inInclusiveRange(0, part.optionCount - 1),
              );
            }
          }
        }
      }
    });

    test('a look from a peep writes that peep back', () {
      for (var head = 0; head < 46; head++) {
        for (final (face, hair, extra) in [(0, 0, 0), (29, 16, 8), (5, 3, 2)]) {
          final peep = head << 24 | face << 16 | hair << 8 | extra;
          for (final rest in [0, 1249919, 600000, 5]) {
            final look = AvatarLook.from(peep + rest * (1 << 32));
            expect(OpenPeeps.look(look.peepCode), look, reason: '$peep $rest');
          }
        }
      }
    });

    test('every look has a peep, as near as peeps allow', () {
      for (var i = 0; i < 300; i++) {
        final look = _base.shuffled(Random(i));
        final peep = look.peepCode;
        expect(peep, inInclusiveRange(0, OpenPeeps.codes - 1));
        final back = OpenPeeps.look(peep);
        expect(back.skin == 3 ? 2 : back.skin, look.skin == 3 ? 2 : look.skin);
        expect(back.ink, look.ink);
        expect(back.background, look.background);
        expect(back.pattern, look.pattern);
      }
      expect(_most.peepCode, lessThan(OpenPeeps.codes));
    });
  });

  // Pin the rest of each list here once real art replaces the placeholders.
  test('"none" stays first where there is one', () {
    expect(FacialHair.atoms.first.isNone, isTrue);
    expect(Accessories.atoms.first.isNone, isTrue);
  });

  group('clashes', () {
    int at(AvatarPart part, String name) =>
        [for (var i = 0; i < part.optionCount; i++) part.atomAt(i)?.name]
            .indexOf(name);
    AvatarLook look(Map<AvatarPart, String> parts) => parts.entries.fold(
      _base,
      (l, e) => l.withPart(e.key, at(e.key, e.value)),
    );

    test('name parts that exist', () {
      for (final (part, name) in AvatarLook.clashParts) {
        expect(at(part, name), greaterThanOrEqualTo(0), reason: name);
      }
    });

    test('are the pairs that draw badly', () {
      const hijabHoops = {
        AvatarPart.head: 'hijab',
        AvatarPart.accessory: 'gold_hoops',
      };
      expect(look(hijabHoops).clashes, isTrue);
      expect(look({...hijabHoops, AvatarPart.head: 'gele'}).clashes, isFalse);
      expect(
        look({AvatarPart.head: 'gele', AvatarPart.accessory: 'headphones'})
            .clashes,
        isTrue,
      );
      expect(
        look({AvatarPart.face: 'kiss', AvatarPart.facialHair: 'moustache'})
            .clashes,
        isTrue,
      );
      expect(_base.clashes, isFalse);
    });

    test('a shuffle never makes one', () {
      for (final style in AvatarStyle.values) {
        for (var i = 0; i < 400; i++) {
          expect(_base.shuffled(Random(i), style: style).clashes, isFalse);
        }
      }
    });

    test('a shuffle changes the other part to keep one it is told to', () {
      final kept = look({AvatarPart.accessory: 'gold_hoops'});
      final mouth = look({AvatarPart.facialHair: 'handlebar'});
      for (var i = 0; i < 200; i++) {
        final a = kept.shuffled(Random(i), keep: {AvatarPart.accessory});
        expect(a.accessory, kept.accessory);
        expect(a.clashes, isFalse);
        final b = mouth.shuffled(Random(i), keep: {AvatarPart.facialHair});
        expect(b.facialHair, mouth.facialHair);
        expect(b.clashes, isFalse);
      }
      // Both kept: the player chose them.
      final both = look({
        AvatarPart.head: 'hijab',
        AvatarPart.accessory: 'earbuds',
      });
      expect(
        both
            .shuffled(Random(1), keep: {AvatarPart.head, AvatarPart.accessory})
            .clashes,
        isTrue,
      );
    });
  });

  test('a shuffle draws in black, unless the pen is kept', () {
    final blue = _base.copyWith(ink: 1);
    for (final style in AvatarStyle.values) {
      for (var i = 0; i < 200; i++) {
        expect(blue.shuffled(Random(i), style: style).ink, 0);
        expect(
          blue.shuffled(Random(i), style: style, keep: {AvatarPart.ink}).ink,
          1,
        );
      }
    }
  });

  test('"pick for me" skips locked outfits', () {
    AvatarUnlocks.configure(const AvatarUnlockRules(outfits: {'tee': 1}));
    addTearDown(() => AvatarUnlocks.configure(AvatarUnlockRules.none));
    for (var i = 0; i < 50; i++) {
      final look = _base.shuffled(Random(i)).copyWith(outfit: 0, pose: 0);
      expect(look.outfitAtom.name, isNot('tee'));
    }
  });

  /// The clothes [look] wears head to toe.
  String fullBody(AvatarLook look) {
    final pose = look.poseAtom;
    if (pose.directoryName == 'pose/wheelchair') return pose.name;
    // Outfits with no pose of their own stand in a drawing named after them.
    if (!Pose.atoms.contains(pose)) return pose.name;
    return Body
        .atoms[AvatarLook.outfitWornBy(Pose.atoms.indexOf(pose) + 1) - 1]
        .name;
  }

  final wheelchair = Pose.atoms.indexWhere((p) => p.name == 'wheelchair') + 1;

  test('the close-up and the full body wear the same, whatever is saved', () {
    for (var outfit = 0; outfit <= Body.atoms.length; outfit++) {
      for (var pose = 0; pose <= Pose.atoms.length; pose++) {
        final look = _base.copyWith(outfit: outfit, pose: pose);
        expect(fullBody(look), look.outfitAtom.name, reason: '$outfit $pose');
      }
    }
  });

  test('only the wheelchair has no clothes of its own', () {
    for (var i = 1; i <= Pose.atoms.length; i++) {
      expect(AvatarLook.outfitWornBy(i) == 0, i == wheelchair, reason: '$i');
    }
  });

  test('picking an outfit or a pose changes both', () {
    for (var i = 1; i <= Body.atoms.length; i++) {
      for (final pose in [0, 1, wheelchair, Pose.atoms.length]) {
        final look = _base.copyWith(pose: pose).withPart(AvatarPart.outfit, i);
        expect(look.outfitAtom, Body.atoms[i - 1]);
        expect(fullBody(look), Body.atoms[i - 1].name);
        if (pose == wheelchair) expect(look.pose, wheelchair);
      }
    }
    for (var i = 1; i <= Pose.atoms.length; i++) {
      final look = _base.withPart(AvatarPart.pose, i);
      expect(look.pose, i);
      expect(look.outfit, look.wornOutfit);
    }
  });

  test('a shuffle that keeps the clothes or the pose keeps its word', () {
    for (var i = 0; i < 200; i++) {
      final look = _base.shuffled(Random(i));
      expect(look.outfit, look.wornOutfit);
      final clothes = look.shuffled(Random(i), keep: {AvatarPart.outfit});
      expect(clothes.outfitAtom, look.outfitAtom);
      expect(fullBody(clothes), look.outfitAtom.name);
      final pose = look.shuffled(Random(i), keep: {AvatarPart.pose});
      expect(pose.pose, look.pose);
      expect(fullBody(pose), pose.outfitAtom.name);
    }
  });

  test('shuffling keeps what it is told to', () {
    final look = _base.copyWith(facialHair: 1, accessory: 2, pose: 3);
    for (var i = 0; i < 50; i++) {
      final next = look.shuffled(
        Random(i),
        keep: {AvatarPart.facialHair, AvatarPart.accessory, AvatarPart.pose},
      );
      expect((next.facialHair, next.accessory, next.pose), (1, 2, 3));
    }
  });

  test('a shuffle never puts facial hair with a hijab', () {
    for (var i = 0; i < 2000; i++) {
      final look = _base.shuffled(Random(i));
      if (Head.atoms[look.head].name.contains('hijab')) {
        expect(look.facialHair, 0);
      }
    }
  });

  test('styles only name parts that exist, and never the same one twice', () {
    for (final style in AvatarStyle.values) {
      for (final MapEntry(key: part, value: names) in style.own.entries) {
        final all = {
          for (var i = 0; i < part.optionCount; i++) part.atomAt(i)?.name,
        };
        expect(all, containsAll(names), reason: '$style $part');
      }
    }
    for (final part in AvatarPart.values) {
      final both = (AvatarStyle.feminine.own[part] ?? const {}).intersection(
        AvatarStyle.masculine.own[part] ?? const {},
      );
      expect(both, isEmpty, reason: '$part');
    }
  });

  test('a styled shuffle has its own parts and none of the other style', () {
    for (final (style, other) in [
      (AvatarStyle.feminine, AvatarStyle.masculine),
      (AvatarStyle.masculine, AvatarStyle.feminine),
    ]) {
      for (var i = 0; i < 2000; i++) {
        final look = _base.shuffled(Random(i), style: style);
        final parts = AvatarPart.values;
        final seen = [
          AvatarPart.head,
          AvatarPart.facialHair,
          AvatarPart.outfit,
        ];
        expect(seen.any((p) => style.owns(p, look.valueOf(p))), isTrue);
        expect(parts.any((p) => other.owns(p, look.valueOf(p))), isFalse);
      }
    }
  });

  test('a styled shuffle still keeps what it is told to', () {
    final beard = FacialHair.atoms.indexWhere((a) => a.name == 'beard');
    final low = Head.atoms.indexWhere((a) => a.name == 'low_cut');
    final look = _base.copyWith(head: low, facialHair: beard);
    for (var i = 0; i < 200; i++) {
      final next = look.shuffled(
        Random(i),
        keep: {AvatarPart.head, AvatarPart.facialHair},
        style: AvatarStyle.feminine,
      );
      expect((next.head, next.facialHair), (low, beard));
    }
  });

  test('every mood has its own face', () {
    final names = {for (final m in AvatarMood.values) _base.faceFor(m).name};
    expect(names, hasLength(AvatarMood.values.length));
  });

  test('atom lists and SVG files match, canvas sizes included', () {
    final atoms = [
      ...Head.atoms,
      ...Face.atoms,
      ...FacialHair.atoms,
      ...Accessories.atoms,
      ...Body.atoms,
      ...Pose.atoms,
    ].where((a) => !a.isNone);
    final listed = <String>{};
    for (final a in atoms) {
      final path = 'assets/nnipa/${a.directoryName}/${a.name}.svg';
      final size = '${a.imageWidth.toInt()} ${a.imageHeight.toInt()}';
      listed.add(path);
      expect(
        File(path).readAsStringSync(),
        contains('viewBox="0 0 $size"'),
        reason: path,
      );
    }
    // The wheelchair, once for each outfit.
    for (var i = 1; i <= Body.atoms.length; i++) {
      final a = _base.copyWith(outfit: i, pose: wheelchair).poseAtom;
      final path = 'assets/nnipa/${a.directoryName}/${a.name}.svg';
      expect(
        File(path).readAsStringSync(),
        contains('viewBox="0 0 1000 1000"'),
        reason: path,
      );
      listed.add(path);
    }
    // Standing, for the outfits no pose wears.
    for (var i = 1; i <= Body.atoms.length; i++) {
      final a = _base.copyWith(outfit: i, pose: 0).poseAtom;
      final path = 'assets/nnipa/${a.directoryName}/${a.name}.svg';
      expect(
        File(path).readAsStringSync(),
        contains(
          'viewBox="0 0 ${a.imageWidth.toInt()} ${a.imageHeight.toInt()}"',
        ),
        reason: path,
      );
      listed.add(path);
    }
    final files = Directory('assets/nnipa')
        .listSync(recursive: true)
        .whereType<File>()
        .map((f) => f.path.replaceAll(r'\', '/'))
        .toSet();
    expect(files, listed);
  });
}
