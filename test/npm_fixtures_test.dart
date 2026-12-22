import 'dart:convert';
import 'dart:io';
import 'dart:math';

import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:nnipa_avatar/nnipa_avatar.dart';

/// The lists the npm package in `npm/` is built from.
final _dataFile = File('npm/data.json');

/// What it must reproduce. Its tests read this file, so a change in behaviour
/// here that the port doesn't have yet fails there.
final _fixturesFile = File('npm/test/fixtures.json');

const _base = AvatarLook(head: 0, face: 0, facialHair: 0, accessory: 0);

String _hex(Color c) =>
    '#${(c.toARGB32() & 0xffffff).toRadixString(16).padLeft(6, '0')}';

List<int> _fields(AvatarLook l) => [
  l.head, l.face, l.facialHair, l.accessory, l.skin, l.ink, l.outfit, //
  l.pose, l.background, l.pattern,
];

String _art(NnipaAtom a) => '${a.directoryName}/${a.name}';

Map<String, Object?> _look(AvatarLook l) => {
  'code': l.code,
  'fields': _fields(l),
  'outfit': _art(l.outfitAtom),
  'pose': _art(l.poseAtom),
  'worn': l.wornOutfit,
  'seed': l.seed,
  'peep': l.peepCode,
  'clashes': l.clashes,
};

/// Strings that look like codes, or nearly.
List<String> _strings() {
  final rng = Random(5);
  const chars =
      'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_';
  return [
    '', 'n', 'n1', 'n1A', 'n1AA', 'n1AQ', 'n1AR', 'n1AQ=', 'n1AQ==', //
    'n1AQ===', 'n1AQE=', 'n1AQF', 'n1AQ%3D%3D', 'n1AQE%3D', 'n1AQ%3d%3d',
    'n1AQID====', 'n1=', 'n1====', 'n1gA', 'n1gIA', 'n1gIAA', 'n1gICAgAA',
    'n1gICAgIAA', 'n1_38', 'n1/38', 'n1-_-_', 'n1+/+/', 'n2AQID', 'N1AQID',
    'n1 AQI', 'n1AQID\n', 'player-1', 'Kofi Ɔ 👋', 'n1AgEBAQECAgEBAQ',
    'n1${'A' * 62}', 'n1${'A' * 63}', 'n1${'A' * 60}',
    for (var i = 0; i < 150; i++)
      'n1${[for (var j = rng.nextInt(18); j >= 0; j--) chars[rng.nextInt(64)]].join()}',
    for (var i = 0; i < 20; i++) 'player-${rng.nextInt(1 << 30)}',
  ];
}

Map<String, Object?> _data() {
  final theme = NnipaTheme.fromColorScheme(ThemeData().colorScheme);
  return {
    'parts': {
      for (final part in AvatarPart.values)
        part.name: [
          for (var i = 0; i < part.optionCount; i++)
            switch (part.atomAt(i)) {
              final a? => [_art(a), a.imageWidth, a.imageHeight],
              null => null,
            },
        ],
    },
    'colors': {
      'skinTones': AvatarLook.skinTones.map(_hex).toList(),
      'inks': AvatarLook.inks.map(_hex).toList(),
    },
    'styles': {
      for (final style in AvatarStyle.values)
        style.name: {
          for (final MapEntry(:key, :value) in style.own.entries)
            key.name: value.toList(),
        },
    },
    'notShuffled': {
      for (final MapEntry(:key, :value) in AvatarLook.notShuffled.entries)
        key.name: value.toList(),
    },
    'outfitWornBy': [
      for (var i = 0; i <= Pose.atoms.length; i++) AvatarLook.outfitWornBy(i),
    ],
    'moods': {
      for (final mood in AvatarMood.values) mood.name: _base.faceFor(mood).name,
    },
    'theme': {
      'card': _hex(theme.card),
      'ink': _hex(theme.ink),
      'highlight': _hex(theme.highlight),
      'backgrounds': theme.backgrounds.map(_hex).toList(),
    },
  };
}

Map<String, Object?> _fixtures() {
  final numbers = Random(9);
  final theme = NnipaTheme.fromColorScheme(ThemeData().colorScheme);
  return {
    'clashParts': [
      for (final (part, name) in AvatarLook.clashParts) [part.name, name],
    ],
    'random': [
      for (final seed in [0, 1, 42, 0x3fffffff, 0x7ffffffe])
        () {
          final r = Random(seed);
          return {
            'seed': seed,
            'ints': [
              for (final max in [5, 8, 76, 1000003, 1 << 30, 3, 1]) //
                [max, r.nextInt(max)],
            ],
            'doubles': [r.nextDouble(), r.nextDouble()],
          };
        }(),
    ],
    'parse': [
      for (final s in _strings())
        {
          'string': s,
          'isCode': AvatarLook.isCode(s),
          'code': AvatarLook.parse(s).code,
        },
    ],
    'from': [
      for (final n in <num>[
        0, 1, -5, 1.9, 0xffffffff, 0x100000000, OpenPeeps.codes - 1, //
        OpenPeeps.codes, OpenPeeps.codes + 1, OpenPeeps.codes + 987654321987,
        for (var i = 0; i < 60; i++)
          (numbers.nextDouble() * OpenPeeps.codes * 1.6).floor(),
      ])
        {'number': n, 'code': AvatarLook.from(n).code},
    ],
    'shuffles': [
      for (final style in AvatarStyle.values)
        for (var seed = 0; seed < 80; seed++)
          {
            'style': style.name,
            'seed': seed,
            'look': _look(_base.shuffled(Random(seed), style: style)),
          },
    ],
    // One part kept at a time, starting from a different look each time.
    'keeps': [
      for (final part in AvatarPart.values)
        for (final style in AvatarStyle.values)
          for (var seed = 0; seed < 12; seed++)
            () {
              final from = _base.shuffled(Random(seed + 500));
              return {
                'part': part.name,
                'style': style.name,
                'seed': seed,
                'from': from.code,
                'code': from
                    .shuffled(Random(seed), keep: {part}, style: style)
                    .code,
              };
            }(),
    ],
    // Every option of the clothes, set one at a time.
    'withPart': [
      for (final part in [AvatarPart.outfit, AvatarPart.pose])
        for (var i = 0; i < part.optionCount; i++)
          () {
            final from = _base.shuffled(Random(i));
            return {
              'part': part.name,
              'i': i,
              'from': from.code,
              'look': _look(from.withPart(part, i)),
            };
          }(),
    ],
    'locked': () {
      AvatarUnlocks.configure(_rules);
      try {
        return [
          for (var seed = 0; seed < 60; seed++)
            {
              'seed': seed,
              'earned': [if (seed.isOdd) 1],
              'look': _look(
                _base.shuffled(Random(seed), earnedBadges: {if (seed.isOdd) 1}),
              ),
              'picked': _look(
                AvatarLook(
                  head: seed,
                  face: seed % 42,
                  facialHair: seed % 20,
                  accessory: 0,
                ),
              ),
            },
        ];
      } finally {
        AvatarUnlocks.configure(AvatarUnlockRules.none);
      }
    }(),
    'classic': [
      for (var seed = 0; seed < 100 * 7919; seed += 7919)
        () {
          final color = theme.background(0, seed);
          return [seed, _hex(color), _hex(NnipaTheme.inkOn(color))];
        }(),
    ],
  };
}

/// Matches `rules` in `npm/test/look.test.js`.
const _rules = AvatarUnlockRules(
  outfits: {'tee': 1, 'fugu': 2, 'kaba': 1},
  poses: {'standing': 1, 'azonto': 2},
  inks: {2: 1},
  backgrounds: {3: 2},
  patterns: {1: 1},
);

/// [value] as JSON with one entry a line, so changes show as readable diffs.
String _json(Map<String, Object?> value) {
  String list(List<Object?> v) =>
      '[\n${v.map((e) => '    ${jsonEncode(e)}').join(',\n')}\n  ]';
  final entries = [
    for (final MapEntry(:key, :value) in value.entries)
      '  "$key": ${value is List ? list(value) : jsonEncode(value)}',
  ];
  return '{\n${entries.join(',\n')}\n}\n';
}

void main() {
  test('the npm package is built from and tested against this one', () {
    for (final (file, value) in [
      (_dataFile, _data()),
      (_fixturesFile, _fixtures()),
    ]) {
      final text = _json(value);
      if (autoUpdateGoldenFiles) file.writeAsStringSync(text);
      expect(
        file.readAsStringSync().replaceAll('\r\n', '\n') == text,
        isTrue,
        reason:
            '${file.path} is out of date. Run `flutter test --update-goldens '
            'test/npm_fixtures_test.dart`, then `npm test` in npm/ to see '
            'whether the port needs changing.',
      );
    }
  }, skip: Directory('npm').existsSync() ? false : 'only in the repository');
}
