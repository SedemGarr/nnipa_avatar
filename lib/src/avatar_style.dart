import 'package:nnipa_avatar/src/avatar_look.dart';
import 'package:nnipa_avatar/src/studio/avatar_parts.dart';

/// The feel of a shuffled look. It only steers [AvatarLook.shuffled]: it
/// isn't saved in the avatar, and players can still choose any part.
enum AvatarStyle {
  /// Anything goes with anything.
  any,
  feminine,
  masculine;

  /// Parts a [feminine] shuffle draws and a [masculine] one doesn't. Parts in
  /// neither map are for both, so new art is shared unless it's added here.
  static const Map<AvatarPart, Set<String>> _feminine = {
    AvatarPart.head: {
      'afro_puffs', 'cornrows_bun', 'box_braids', 'duku', 'bantu_knots', //
      'blonde_curls', 'ponytail', 'bob', 'long_waves', 'hijab', 'high_duku',
      'gold_headband', 'grey_bun', 'cornrows', 'space_buns', 'crown_braid',
      'fulani_braids', 'pink_braids', 'straight_long', 'honey_long',
      'pink_bob', 'puff_headband', 'kente_wrap', 'satin_bonnet',
      'teal_hijab', 'cream_hijab', 'gold_updo', 'swim_afro_bun',
      'knotless_braids', 'half_up', 'pixie_cut', 'gele', 'silver_bob',
    },
    AvatarPart.face: {'glam', 'plum_lips'},
    AvatarPart.accessory: {
      'gold_hoops', 'beads_and_hoops', 'cat_eye_glasses', 'nose_ring', //
      'beaded_earrings', 'ear_flower', 'pearls', 'cowrie_choker',
      'nose_stud',
    },
    AvatarPart.outfit: {
      'kaba', 'ankara_dress', 'ankara_jumpsuit', 'sundress', //
      'lace_kaba', 'kente_kaba', 'purple_kaba', 'smock_kaba', 'kente_slip',
      'slip_dress', 'tennis_dress', 'denim_dress', 'tiered_dress',
    },
    AvatarPart.pose: {
      'kaba', 'ankara_dress', 'ankara_jumpsuit', 'sundress', //
      'lace_kaba', 'kente_kaba', 'purple_kaba', 'orange_seller',
    },
  };

  /// The other way round.
  static const Map<AvatarPart, Set<String>> _masculine = {
    AvatarPart.head: {
      'bald', 'low_cut', 'high_top', 'durag', 'snapback', 'fugu_cap', //
      'grey_low_cut', 'side_part_fade', 'white_kufi', 'backwards_cap',
      'grey_balding', 'blonde_fade', 'cornrow_fade', 'kente_kufi',
    },
    AvatarPart.facialHair: {
      'beard', 'moustache', 'goatee', 'stubble', 'grey_beard', //
      'chin_strap', 'long_beard', 'soul_patch', 'sideburns',
      'grey_moustache', 'handlebar', 'boxed_beard', 'mutton_chops',
      'pencil_moustache', 'braided_beard', 'patchy_beard', 'grey_goatee',
      'imperial', 'horseshoe', 'grey_stubble', 'sunnah_beard',
    },
    AvatarPart.accessory: {'bow_tie'},
    AvatarPart.outfit: {
      'kente_cloth', 'wax_cloth', 'fugu', 'fugu_red', 'kaftan', 'jalabiya', //
    },
    AvatarPart.pose: {
      'kente_cloth', 'kente_seated', 'wax_cloth', 'fugu', 'fugu_red', //
      'kaftan', 'jalabiya',
    },
  };

  /// The names of the parts that belong to this style alone.
  Map<AvatarPart, Set<String>> get own => switch (this) {
    any => const {},
    feminine => _feminine,
    masculine => _masculine,
  };

  Map<AvatarPart, Set<String>> get _others => switch (this) {
    any => const {},
    feminine => _masculine,
    masculine => _feminine,
  };

  /// Whether a shuffle in this style may draw option [i] of [part].
  bool allows(AvatarPart part, int i) =>
      !(_others[part]?.contains(part.atomAt(i)?.name) ?? false);

  /// Whether option [i] of [part] belongs to this style alone.
  bool owns(AvatarPart part, int i) =>
      own[part]?.contains(part.atomAt(i)?.name) ?? false;
}
