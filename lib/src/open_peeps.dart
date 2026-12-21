import 'package:nnipa_avatar/src/atoms/accessories.dart';
import 'package:nnipa_avatar/src/atoms/body.dart';
import 'package:nnipa_avatar/src/atoms/face.dart';
import 'package:nnipa_avatar/src/atoms/facial_hair.dart';
import 'package:nnipa_avatar/src/atoms/head.dart';
import 'package:nnipa_avatar/src/atoms/pose.dart';
import 'package:nnipa_avatar/src/avatar_look.dart';
import 'package:nnipa_avatar/src/models/nnipa_atom.dart';

/// Reads avatars saved by open_peeps_avatar (0.4 and before), so a game that
/// moves to nnipas keeps every player's look, or as near as the art allows.
///
/// Every peep code is below [OpenPeeps.codes], and every nnipa code at or
/// above it, so a saved number always says which it is.
abstract final class OpenPeeps {
  /// One more than the largest peep code: 2^32 for the head, face, facial
  /// hair and accessory, times the slots for skin (8), pen (6), outfit (31),
  /// pose (35), background (6) and pattern (4).
  static const int codes = 5368365522616320;

  // Each list is in open_peeps_avatar's order, naming the nnipa part that
  // takes its place.

  static const List<String> _heads = [
    'afro', 'bob', 'bob', 'bantu_knots', 'low_cut', 'duku', 'cornrows_bun', //
    'afro_puffs', 'cornrows', 'box_braids', 'high_top', 'high_top',
    'grey_bun', 'grey_afro', 'grey_low_cut', 'hijab', 'long_waves', 'afro',
    'straight_long', 'curly_fringe', 'bob', 'bob', 'long_waves',
    'curly_fringe', 'blonde_curls', 'ponytail', 'straight_long', 'mohawk',
    'short_twists', 'bald', 'bald', 'grey_balding', 'side_part_fade',
    'low_cut', 'side_part_fade', 'short_twists', 'low_cut', 'low_cut',
    'finger_waves', 'side_part_fade', 'short_locs', 'kente_wrap',
    'short_twists', 'short_twists', 'beanie', 'straw_hat',
  ];

  static const List<String> _faces = [
    'angry', 'shocked', 'bored', 'eyes_closed', 'wink', 'worried', //
    'worried', 'smug', 'kiss', 'side_eye', 'determined', 'tongue_out', 'grin',
    'eyes_closed', 'shocked', 'side_eye', 'heart_eyes', 'heart_eyes',
    'tongue_out', 'wise', 'angry', 'determined', 'smile', 'laugh',
    'joy_tears', 'gap_tooth', 'sad', 'side_eye', 'sleepy', 'angry',
  ];

  static const List<String> _facialHair = [
    'none', 'chin_strap', 'beard', 'beard', 'long_beard', 'grey_beard', //
    'goatee', 'goatee', 'moustache', 'handlebar', 'handlebar', 'moustache',
    'moustache', 'moustache', 'moustache', 'handlebar', 'grey_moustache',
  ];

  static const List<String> _accessories = [
    'none', 'eyepatch', 'glasses', 'glasses', 'square_glasses', 'glasses', //
    'square_glasses', 'sunglasses', 'sunglasses',
  ];

  static const List<String> _outfits = [
    'blazer', 'ankara_shirt', 'kente_shirt', 'tee', 'kente_pocket_tee', //
    'ankara_dress', 'striped_tee', 'puffer_jacket', 'polo',
    'basketball_vest', 'hoodie', 'adinkra_tee', 'batik_shirt',
    'ankara_bomber', 'adinkra_tee', 'denim_jacket', 'cardigan',
    'leather_jacket', 'jersey', 'kente_pocket_tee', 'striped_tee',
    'turtleneck', 'cardigan', 'tee', 'adinkra_tee', 'adinkra_tee',
    'adinkra_tee', 'jersey', 'turtleneck', 'adinkra_tee',
  ];

  /// Peep skin tones, lightest first after the first, which is no colour at
  /// all: the paper shows through. That one gets the nnipa default.
  static const List<int> _skins = [0, 7, 7, 6, 5, 4, 1, 2];

  /// open_peeps_avatar's last pose; the others become the plain pose in the
  /// player's clothes.
  static const int _wheelchair = 34;

  /// The peep skin for each nnipa skin tone: the nearest shade.
  static const List<int> _peepSkins = [0, 6, 7, 7, 5, 4, 3, 1];

  /// The open_peeps_avatar code that draws nearest to [look], for apps that
  /// still read peeps. Parts peeps have no match for become a smile, a
  /// beard if there's facial hair, and otherwise the first option.
  static int code(AvatarLook look) {
    int find(List<String> names, String name, int otherwise) {
      final i = names.indexOf(name);
      return i < 0 ? otherwise : i;
    }

    final head = find(_heads, Head.atoms[look.head].name, 0);
    final face = find(
      _faces,
      Face.atoms[look.face].name,
      _faces.indexOf('smile'),
    );
    final facialHair = look.facialHair == 0
        ? 0
        : find(_facialHair, FacialHair.atoms[look.facialHair].name, 2);
    final accessory = find(
      _accessories,
      Accessories.atoms[look.accessory].name,
      0,
    );
    final outfit = find(_outfits, look.outfitAtom.name, -1) + 1;
    final pose = look.poseAtom.directoryName.endsWith('wheelchair')
        ? _wheelchair
        : 0;
    final skin = _peepSkins[look.skin.clamp(0, _peepSkins.length - 1)];
    final ink = look.ink < 6 ? look.ink : 0;
    final background = look.background < 6 ? look.background : 0;
    final pattern = look.pattern < 4 ? look.pattern : 0;
    // Plain arithmetic: bit shifts are 32-bit on the web.
    final ext =
        skin +
        8 *
            (ink +
                6 * (outfit + 31 * (pose + 35 * (background + 6 * pattern))));
    final peep =
        head * 0x1000000 + face * 0x10000 + facialHair * 0x100 + accessory;
    return ext * 0x100000000 + peep;
  }

  /// What open_peeps_avatar draws for [code], as a nnipa.
  static AvatarLook look(int code) {
    final v = code < 0 ? 0 : code % codes;
    // Not `1 << 32`, which is 0 on the web.
    final peep = v % 0x100000000;
    var rest = v ~/ 0x100000000;
    int take(int slots) {
      final i = rest % slots;
      rest ~/= slots;
      return i;
    }

    // Out-of-range parts wrap, as open_peeps_avatar reads them.
    final head = (peep >> 24) % _heads.length;
    final face = (peep >> 16) % 256 % _faces.length;
    final facialHair = (peep >> 8) % 256 % _facialHair.length;
    final accessory = peep % 256 % _accessories.length;
    final skin = take(8), ink = take(6), outfit = take(31), pose = take(35);
    final background = take(6), pattern = take(4);
    // An outfit picked for them was this one.
    final wore = outfit > 0
        ? outfit - 1
        : (head * 7 + face * 3 + facialHair) % _outfits.length;

    int at(List<NnipaAtom> atoms, String name) =>
        atoms.indexWhere((a) => a.name == name);
    return AvatarLook(
      head: at(Head.atoms, _heads[head]),
      face: at(Face.atoms, _faces[face]),
      facialHair: at(FacialHair.atoms, _facialHair[facialHair]),
      accessory: at(Accessories.atoms, _accessories[accessory]),
      skin: _skins[skin],
      ink: ink,
      outfit: at(Body.atoms, _outfits[wore]) + 1,
      pose: pose == _wheelchair ? at(Pose.atoms, 'wheelchair') + 1 : 0,
      background: background,
      pattern: pattern,
    );
  }
}
