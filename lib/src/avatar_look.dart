import 'dart:convert';
import 'dart:math';
import 'dart:ui';

import 'package:nnipa_avatar/src/models/nnipa.dart';
import 'package:nnipa_avatar/src/models/nnipa_atom.dart';
import 'package:nnipa_avatar/src/atoms/accessories.dart';
import 'package:nnipa_avatar/src/atoms/body.dart';
import 'package:nnipa_avatar/src/atoms/face.dart';
import 'package:nnipa_avatar/src/atoms/facial_hair.dart';
import 'package:nnipa_avatar/src/atoms/head.dart';
import 'package:nnipa_avatar/src/atoms/pose.dart';
import 'package:nnipa_avatar/src/avatar_style.dart';
import 'package:nnipa_avatar/src/open_peeps.dart';
import 'package:nnipa_avatar/src/studio/avatar_parts.dart';
import 'package:nnipa_avatar/src/unlocks.dart';

/// A passing expression, shown instead of the player's chosen face.
enum AvatarMood {
  neutral,
  happy,
  laughing,
  sad,
  shocked,
  smug,
  thinking,
  blink,
}

/// Code-drawn props shown in context (not saved), e.g. a crown for #1.
enum AvatarProp { none, crown, sparkle }

/// Everything about a player's avatar.
///
/// Saved as a short versioned string ([code]/[parse]). New options go at
/// the END of their list, so adding art never changes a saved look, and new
/// kinds of choice go at the end of the code. [from] also reads the numbers
/// open_peeps_avatar saved, and [peepCode] writes one for apps that still
/// read those.
class AvatarLook {
  final int head;
  final int face;
  final int facialHair;
  final int accessory;

  /// Index into [skinTones].
  final int skin;

  /// Pen colour for lines and hair; 0 = black ink.
  final int ink;

  /// 0 = picked for you, else `Body.atoms[outfit - 1]`. A [pose] that comes
  /// with its own clothes goes first: see [wornOutfit].
  final int outfit;

  /// 0 = picked for you, else `Pose.atoms[pose - 1]`.
  final int pose;

  /// 0 = the classic colour derived from the avatar, else a paper colour.
  final int background;

  /// 0 = plain, 1 dots, 2 grid, 3 stripes.
  final int pattern;

  const AvatarLook({
    required this.head,
    required this.face,
    required this.facialHair,
    required this.accessory,
    this.skin = 0,
    this.ink = 0,
    this.outfit = 0,
    this.pose = 0,
    this.background = 0,
    this.pattern = 0,
  });

  // ── Options ───────────────────────────────────────────────────────────────

  static const List<Color> skinTones = [
    Color(0xFF8D5733),
    Color(0xFF6F4227),
    Color(0xFF55331F),
    Color(0xFF3B2417),
    Color(0xFFA9714A),
    Color(0xFFC68C5C),
    Color(0xFFE2B184),
    Color(0xFFF3CBA5),
  ];

  static const List<Color> inks = [
    Color(0xFF000000),
    Color(0xFF1F3FA0),
    Color(0xFFB3261E),
    Color(0xFF1B6B3A),
    Color(0xFF5B2A86),
    Color(0xFF5A5A5A),
  ];

  static const int backgrounds = 6;
  static const int patterns = 4;

  // ── Codes ─────────────────────────────────────────────────────────────────
  //
  // A look is saved as a short string: "n", the format's version, then the
  // parts as unsigned LEB128 numbers in base64url. Parts go in [_fields]
  // order. Trailing zeros are left off, so a reader treats a missing part as
  // 0, which is what lets parts be added at the end without a new version:
  // older readers skip what they don't know, newer ones default what's
  // missing. Bump the version only for a change older readers would misread.

  static const String _prefix = 'n';
  static const int _version = 1;

  /// The longest code [parse] reads; anything longer is not a look.
  static const int maxCodeLength = 64;

  List<int> get _fields => [
    head,
    face,
    facialHair,
    accessory,
    skin,
    ink,
    outfit,
    pose,
    background,
    pattern,
  ];

  /// This look as a short, versioned string, e.g. `n1AQIDBA`. Store it as is:
  /// [parse] reads it back in this and every later version of the package.
  String get code {
    final fields = _fields;
    var n = fields.length;
    while (n > 0 && fields[n - 1] == 0) {
      n--;
    }
    final bytes = <int>[];
    for (var v in fields.take(n)) {
      assert(v >= 0);
      while (v >= 0x80) {
        bytes.add(v % 0x80 + 0x80);
        v ~/= 0x80;
      }
      bytes.add(v);
    }
    return '$_prefix$_version${base64Url.encode(bytes).replaceAll('=', '')}';
  }

  /// Reads a [code]. Never throws: codes come from storage and other
  /// players' devices. Parts this version doesn't have (from a newer app)
  /// fall back to the first option or none, and a code that isn't a look at
  /// all, or is from a format this version can't read, gives a look of its
  /// own that's the same every time.
  factory AvatarLook.parse(String code) {
    final fields = _read(code);
    if (fields == null) return _standIn(code);
    int at(int i, int options) {
      final v = i < fields.length ? fields[i] : 0;
      return v < options ? v : 0;
    }

    return AvatarLook(
      head: at(0, Head.atoms.length),
      face: at(1, Face.atoms.length),
      facialHair: at(2, FacialHair.atoms.length),
      accessory: at(3, Accessories.atoms.length),
      skin: at(4, skinTones.length),
      ink: at(5, inks.length),
      outfit: at(6, Body.atoms.length + 1),
      pose: at(7, Pose.atoms.length + 1),
      background: at(8, backgrounds),
      pattern: at(9, patterns),
    );
  }

  /// Whether [code] is one [parse] reads as a look of this format, rather
  /// than standing in for something it can't read.
  static bool isCode(String code) => _read(code) != null;

  static List<int>? _read(String code) {
    if (code.length < 2 || code.length > maxCodeLength) return null;
    if (code[0] != _prefix || code[1] != '$_version') return null;
    final List<int> bytes;
    try {
      final body = code.substring(2);
      bytes = base64Url.decode(body.padRight((body.length + 3) ~/ 4 * 4, '='));
    } on FormatException {
      return null;
    }
    final fields = <int>[];
    var v = 0, scale = 1;
    for (final b in bytes) {
      v += (b % 0x80) * scale;
      if (b < 0x80) {
        fields.add(v);
        v = 0;
        scale = 1;
      } else {
        scale *= 0x80;
        // No part has anywhere near 2^28 options.
        if (scale > 0x10000000) return null;
      }
    }
    // A number cut off part way.
    if (scale != 1) return null;
    return fields;
  }

  /// A look for something that isn't a code this version can read.
  static AvatarLook _standIn(String code) {
    var h = 0;
    for (final c in code.codeUnits) {
      h = (h * 31 + c) % 0x7fffffff;
    }
    return const AvatarLook(
      head: 0,
      face: 0,
      facialHair: 0,
      accessory: 0,
    ).shuffled(Random(h));
  }

  /// Reads anything an app may have saved for an avatar: a [code], an
  /// open_peeps_avatar number (see [OpenPeeps.look]) or a number from
  /// nnipa_avatar before codes were strings. Anything else, null included,
  /// gives the first look.
  factory AvatarLook.from(Object? saved) => switch (saved) {
    final String code => AvatarLook.parse(code),
    final num n when n.isFinite => AvatarLook._fromNumber(n.toInt()),
    _ => const AvatarLook(head: 0, face: 0, facialHair: 0, accessory: 0),
  };

  /// The nearest open_peeps_avatar code, for apps that still read numbers:
  /// keep saving it next to [code] while older versions of the app are in
  /// use. See [OpenPeeps.code].
  int get peepCode => OpenPeeps.code(this);

  /// A number that comes from the person alone (not the background), the
  /// same on every platform: for things picked "for you", such as the
  /// classic background colour.
  int get seed {
    var h = 17;
    for (final v in _fields.take(8)) {
      h = (h * 131 + v) % 0x3fffffff;
    }
    return h;
  }

  // Numbers saved by nnipa_avatar before codes were strings (never released;
  // read so development saves still open). Slots per part, in order.
  static const List<int> _slots = [128, 64, 32, 64, 16, 16, 128, 64, 16, 6];

  factory AvatarLook._fromNumber(int value) {
    if (value < OpenPeeps.codes) return OpenPeeps.look(value);
    var rest = value - OpenPeeps.codes;
    final fields = [
      for (final slots in _slots) (rest % slots, rest ~/= slots).$1,
    ];
    return AvatarLook.parse(
      AvatarLook(
        head: fields[0],
        face: fields[1],
        facialHair: fields[2],
        accessory: fields[3],
        skin: fields[4],
        ink: fields[5],
        outfit: fields[6],
        pose: fields[7],
        background: fields[8],
        pattern: fields[9],
      ).code,
    );
  }

  // ── Parts ─────────────────────────────────────────────────────────────────

  Nnipa get nnipa => Nnipa(
    head: Head.atoms[head],
    face: Face.atoms[face],
    facialHair: FacialHair.atoms[facialHair],
    accessory: Accessories.atoms[accessory],
  );

  /// The face to draw for [mood] (the player's own face when neutral).
  NnipaAtom faceFor(AvatarMood mood) {
    final name = switch (mood) {
      AvatarMood.neutral => null,
      AvatarMood.happy => 'grin',
      AvatarMood.laughing => 'laugh',
      AvatarMood.sad => 'sad',
      AvatarMood.shocked => 'shocked',
      AvatarMood.smug => 'smug',
      AvatarMood.thinking => 'thinking',
      AvatarMood.blink => 'eyes_closed',
    };
    if (name == null) return Face.atoms[face];
    return Face.atoms.firstWhere(
      (a) => a.name == name,
      orElse: () => Face.atoms[face],
    );
  }

  /// What the poses that aren't named after an outfit wear.
  static const Map<String, String> _wearing = {
    'standing': 'tee',
    'sitting': 'tee',
    'plastic_chair': 'tee',
    'azonto': 'ankara_shirt',
    'arms_crossed': 'adinkra_tee',
    'trophy': 'yellow_jersey',
    'big_die': 'striped_tee',
    'orange_seller': 'market_apron',
    'reading': 'polo',
    'drummer': 'fugu',
    'kente_seated': 'kente_cloth',
    'selfie': 'ankara_bomber',
    'clippers': 'leather_jacket',
    'cedi_fan': 'yellow_jersey',
    'cracked_phone': 'hoodie',
    'pointer': 'purple_kaba',
  };

  /// The wheelchair is drawn in every outfit, so a change of clothes never
  /// means leaving it.
  static const String _wheelchair = 'wheelchair';

  /// The outfit option (1-based) that pose option [pose] comes dressed in, or
  /// 0 if it wears whatever the player does: "picked for you" and the
  /// wheelchair.
  static int outfitWornBy(int pose) {
    if (pose <= 0) return 0;
    final name = Pose.atoms[pose - 1].name;
    final worn = _wearing[name] ?? name;
    return Body.atoms.indexWhere((b) => b.name == worn) + 1;
  }

  /// The outfit option on show, close up and head to toe alike: the pose's
  /// clothes if it comes with some, else [outfit].
  int get wornOutfit {
    final worn = outfitWornBy(pose);
    return worn > 0 ? worn : outfit;
  }

  /// Outfits picked "for you" come only from the free ones, and never a
  /// costume (see [notShuffled]).
  NnipaAtom get outfitAtom {
    if (wornOutfit > 0) return Body.atoms[wornOutfit - 1];
    final free = [
      for (var i = 0; i < Body.atoms.length; i++)
        if (AvatarUnlocks.outfit(i + 1) == null &&
            _shuffles(AvatarPart.outfit, i + 1))
          Body.atoms[i],
    ];
    return free[(head * 7 + face * 3 + facialHair) % free.length];
  }

  /// The pose options (1-based) that come dressed in outfit option [outfit],
  /// leaving out costumes (see [notShuffled]).
  static List<int> _posesWearing(int outfit) => [
    for (var i = 1; i <= Pose.atoms.length; i++)
      if (outfitWornBy(i) == outfit && _shuffles(AvatarPart.pose, i)) i,
  ];

  /// A pose picked "for you" is one in the same clothes, free if there is one.
  NnipaAtom get poseAtom {
    final clothes = outfitAtom;
    if (pose > 0) {
      final atom = Pose.atoms[pose - 1];
      return atom.name == _wheelchair
          ? atom.copyWith(
              name: clothes.name,
              directoryName: 'pose/$_wheelchair',
            )
          : atom;
    }
    final wearing = _posesWearing(Body.atoms.indexOf(clothes) + 1);
    // Outfits without a pose of their own have a drawing of them standing.
    if (wearing.isEmpty) {
      return Pose.atoms.first.copyWith(name: clothes.name);
    }
    final match = wearing.firstWhere(
      (i) => AvatarUnlocks.pose(i) == null,
      orElse: () => wearing.first,
    );
    return Pose.atoms[match - 1];
  }

  Color get skinColor => skinTones[skin.clamp(0, skinTones.length - 1)];
  Color get inkColor => inks[ink.clamp(0, inks.length - 1)];

  AvatarLook copyWith({
    int? head,
    int? face,
    int? facialHair,
    int? accessory,
    int? skin,
    int? ink,
    int? outfit,
    int? pose,
    int? background,
    int? pattern,
  }) => AvatarLook(
    head: head ?? this.head,
    face: face ?? this.face,
    facialHair: facialHair ?? this.facialHair,
    accessory: accessory ?? this.accessory,
    skin: skin ?? this.skin,
    ink: ink ?? this.ink,
    outfit: outfit ?? this.outfit,
    pose: pose ?? this.pose,
    background: background ?? this.background,
    pattern: pattern ?? this.pattern,
  );

  /// Parts a shuffle never draws: costumes, picked on purpose. They are last
  /// in their lists, so leaving them out keeps every seed's look as it was.
  static const Map<AvatarPart, Set<String>> notShuffled = {
    AvatarPart.outfit: {
      'judge_robe', 'slip_dress', 'tennis_dress', 'denim_dress', //
      'tiered_dress',
    },
    AvatarPart.pose: {
      'judge_robe',
      'selfie',
      'clippers',
      'cedi_fan',
      'cracked_phone',
      'pointer',
    },
  };

  static bool _shuffles(AvatarPart part, int i) =>
      !(notShuffled[part]?.contains(part.atomAt(i)?.name) ?? false);

  /// A random look, keeping [keep] parts and never picking locked items.
  ///
  /// Most looks have no facial hair or accessory, and most poses are plain
  /// ones. The pen is always black, unless it's kept. Keeping the pose keeps
  /// its clothes, and the other way round. A [style] leaves out the parts that
  /// belong to the other one, and makes sure the hair, clothes or beard are its
  /// own.
  AvatarLook shuffled(
    Random rng, {
    Set<AvatarPart> keep = const {},
    Set<int> earnedBadges = const {},
    AvatarStyle style = AvatarStyle.any,
  }) {
    int pick(AvatarPart part, int current, int count, {int from = 0}) {
      if (keep.contains(part)) return current;
      final unlocked = [
        for (var i = from; i < count; i++)
          if (AvatarUnlocks.isUnlocked(part, i, earnedBadges) &&
              _shuffles(part, i))
            i,
      ];
      final styled = [
        for (final i in unlocked)
          if (style.allows(part, i)) i,
      ];
      final own = [
        for (final i in styled)
          if (style.owns(part, i)) i,
      ];
      // Few clothes belong to one style, so they'd hardly ever come up.
      final dressUp =
          part == AvatarPart.outfit && own.isNotEmpty && rng.nextInt(5) < 2;
      final options = dressUp
          ? own
          : styled.isEmpty
          ? unlocked
          : styled;
      return options[rng.nextInt(options.length)];
    }

    int pickOptional(AvatarPart part, int current, int count) =>
        !keep.contains(part) && rng.nextInt(5) < 3
        ? 0
        : pick(part, current, count);

    bool unlocked(AvatarPart part, int i) =>
        AvatarUnlocks.isUnlocked(part, i, earnedBadges);

    final int newPose;
    var newOutfit = keep.contains(AvatarPart.outfit)
        ? wornOutfit
        : pick(AvatarPart.outfit, outfit, Body.atoms.length + 1, from: 1);
    if (keep.contains(AvatarPart.pose)) {
      newPose = pose;
    } else {
      final matching = [
        if (newOutfit > 0)
          for (final i in _posesWearing(newOutfit))
            if (unlocked(AvatarPart.pose, i)) i,
      ];
      // Mostly the plain pose in these clothes, or any of them if it's the
      // clothes that are being kept.
      final match = matching.isEmpty
          ? 0
          : keep.contains(AvatarPart.outfit)
          ? matching[rng.nextInt(matching.length)]
          : matching.first;
      final other = pick(AvatarPart.pose, pose, Pose.atoms.length + 1, from: 1);
      final free =
          !keep.contains(AvatarPart.outfit) &&
          unlocked(AvatarPart.outfit, outfitWornBy(other)) &&
          style.allows(AvatarPart.outfit, outfitWornBy(other));
      newPose = free && rng.nextInt(5) == 0 ? other : match;
    }
    if (outfitWornBy(newPose) > 0) newOutfit = outfitWornBy(newPose);

    final newHead = pick(AvatarPart.head, head, Head.atoms.length);
    var newFacialHair = pickOptional(
      AvatarPart.facialHair,
      facialHair,
      FacialHair.atoms.length,
    );
    // Players can pair these, but a shuffle shouldn't.
    if (!keep.contains(AvatarPart.facialHair) &&
        Head.atoms[newHead].name.contains('hijab')) {
      newFacialHair = 0;
    }

    // Shuffles once drew a pen colour too. Its turn is still taken, so a seed
    // gives the same look as before, in black.
    int pickInk() {
      final picked = pick(AvatarPart.ink, ink, inks.length);
      return keep.contains(AvatarPart.ink) ? picked : 0;
    }

    final look = AvatarLook(
      head: newHead,
      face: pick(AvatarPart.face, face, Face.atoms.length),
      facialHair: newFacialHair,
      accessory: pickOptional(
        AvatarPart.accessory,
        accessory,
        Accessories.atoms.length,
      ),
      skin: pick(AvatarPart.skin, skin, skinTones.length),
      ink: pickInk(),
      outfit: newOutfit,
      pose: newPose,
      background: pick(AvatarPart.background, background, backgrounds),
      pattern: pick(AvatarPart.pattern, pattern, patterns),
    );

    // Shared parts alone would look the same in either style, and make-up or
    // a nose ring is too small to see. Hair shows at every size an avatar is
    // drawn at, so that's what changes.
    if (style == AvatarStyle.any ||
        keep.contains(AvatarPart.head) ||
        [
          AvatarPart.head,
          AvatarPart.facialHair,
          AvatarPart.outfit,
        ].any((p) => style.owns(p, look.valueOf(p)))) {
      return look._unclashed(rng, keep, style);
    }
    final own = [
      for (var i = 0; i < Head.atoms.length; i++)
        if (style.owns(AvatarPart.head, i)) i,
    ];
    return look
        .copyWith(head: own[rng.nextInt(own.length)])
        ._unclashed(rng, keep, style);
  }

  // ── Clashes ───────────────────────────────────────────────────────────────

  /// Pairs that draw badly together: earrings on a cloth that covers the
  /// ears, headphones over a brim or a tall wrap, a moustache over a small
  /// mouth. Players can still choose them; a shuffle doesn't.
  static const List<(AvatarPart, Set<String>, AvatarPart, Set<String>)>
  _clashes = [
    (
      AvatarPart.head,
      {'hijab', 'teal_hijab', 'cream_hijab', 'elder_scarf'},
      AvatarPart.accessory,
      {
        'gold_hoops', 'beads_and_hoops', 'earbuds', 'beaded_earrings', //
        'ear_flower', 'ear_cuffs',
      },
    ),
    (
      AvatarPart.head,
      {
        'straw_hat', 'sun_hat', 'chef_hat', 'hard_hat', 'graduation_cap', //
        'chief_crown', 'bucket_hat', 'gele', 'high_duku',
      },
      AvatarPart.accessory,
      {'headphones'},
    ),
    (
      AvatarPart.face,
      {'kiss', 'whistling', 'pout'},
      AvatarPart.facialHair,
      {'moustache', 'handlebar', 'grey_moustache', 'boxed_beard'},
    ),
  ];

  bool _clashBetween((AvatarPart, Set<String>, AvatarPart, Set<String>) clash) {
    final (a, names, b, others) = clash;
    return names.contains(a.atomAt(valueOf(a))?.name) &&
        others.contains(b.atomAt(valueOf(b))?.name);
  }

  /// Every part the clash rules name, for checking they all exist.
  static Iterable<(AvatarPart, String)> get clashParts => [
    for (final (a, names, b, others) in _clashes) ...[
      for (final n in names) (a, n),
      for (final n in others) (b, n),
    ],
  ];

  /// Whether two of the parts draw badly together (see [_clashes]).
  bool get clashes => _clashes.any(_clashBetween);

  /// Drops or changes a part in each clash, never one in [keep]: the
  /// optional part (accessory, facial hair) goes, unless it's what gives the
  /// look its [style], when the other part changes.
  AvatarLook _unclashed(Random rng, Set<AvatarPart> keep, AvatarStyle style) {
    var look = this;
    for (final clash in _clashes) {
      if (!look._clashBetween(clash)) continue;
      final (a, _, b, _) = clash;
      // Facial hair can be what makes a look fit its style: keep it then.
      final change =
          keep.contains(a) ||
              (!keep.contains(b) && !style.owns(b, look.valueOf(b)))
          ? b
          : a;
      if (keep.contains(change)) continue;
      if (change == b) {
        look = look.withPart(b, 0);
        continue;
      }
      // Another option that fits, from the style if this one was.
      final styled = style.owns(a, look.valueOf(a));
      final others = [
        for (var i = 0; i < a.optionCount; i++)
          if (style.allows(a, i) &&
              (!styled || style.owns(a, i)) &&
              !(a == AvatarPart.head &&
                  look.facialHair != 0 &&
                  Head.atoms[i].name.contains('hijab')) &&
              !look.withPart(a, i)._clashBetween(clash))
            i,
      ];
      if (others.isNotEmpty) {
        look = look.withPart(a, others[rng.nextInt(others.length)]);
      } else if (!keep.contains(b)) {
        look = look.withPart(b, 0);
      }
    }
    return look;
  }

  @override
  bool operator ==(Object other) => other is AvatarLook && other.code == code;

  @override
  int get hashCode => code.hashCode;
}

/// The parts players can change in the studio.
enum AvatarPart {
  head,
  face,
  facialHair,
  accessory,
  outfit,
  pose,
  skin,
  ink,
  background,
  pattern,
}
