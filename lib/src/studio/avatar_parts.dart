import 'package:nnipa_avatar/src/atoms/accessories.dart';
import 'package:nnipa_avatar/src/atoms/body.dart';
import 'package:nnipa_avatar/src/atoms/face.dart';
import 'package:nnipa_avatar/src/atoms/facial_hair.dart';
import 'package:nnipa_avatar/src/atoms/head.dart';
import 'package:nnipa_avatar/src/atoms/pose.dart';
import 'package:nnipa_avatar/src/avatar_look.dart';
import 'package:nnipa_avatar/src/models/nnipa_atom.dart';

/// What the studio shows for each customisable part.
extension AvatarPartInfo on AvatarPart {
  /// How many options the part has. Outfit and pose include 0, "picked
  /// for you".
  int get optionCount => switch (this) {
    AvatarPart.head => Head.atoms.length,
    AvatarPart.face => Face.atoms.length,
    AvatarPart.facialHair => FacialHair.atoms.length,
    AvatarPart.accessory => Accessories.atoms.length,
    AvatarPart.outfit => Body.atoms.length + 1,
    AvatarPart.pose => Pose.atoms.length + 1,
    AvatarPart.skin => AvatarLook.skinTones.length,
    AvatarPart.ink => AvatarLook.inks.length,
    AvatarPart.background => AvatarLook.backgrounds,
    AvatarPart.pattern => AvatarLook.patterns,
  };

  /// The art for option [i], or null for "picked for you" and for parts that
  /// aren't art.
  NnipaAtom? atomAt(int i) => switch (this) {
    AvatarPart.head => Head.atoms[i],
    AvatarPart.face => Face.atoms[i],
    AvatarPart.facialHair => FacialHair.atoms[i],
    AvatarPart.accessory => Accessories.atoms[i],
    AvatarPart.outfit => i == 0 ? null : Body.atoms[i - 1],
    AvatarPart.pose => i == 0 ? null : Pose.atoms[i - 1],
    _ => null,
  };
}

/// Reading and setting a look one part at a time.
///
/// The outfit and the pose share one set of clothes, so choosing either
/// brings the other along.
extension AvatarLookParts on AvatarLook {
  int valueOf(AvatarPart part) => switch (part) {
    AvatarPart.head => head,
    AvatarPart.face => face,
    AvatarPart.facialHair => facialHair,
    AvatarPart.accessory => accessory,
    AvatarPart.outfit => wornOutfit,
    AvatarPart.pose => pose,
    AvatarPart.skin => skin,
    AvatarPart.ink => ink,
    AvatarPart.background => background,
    AvatarPart.pattern => pattern,
  };

  AvatarLook withPart(AvatarPart part, int i) => switch (part) {
    AvatarPart.head => copyWith(head: i),
    AvatarPart.face => copyWith(face: i),
    AvatarPart.facialHair => copyWith(facialHair: i),
    AvatarPart.accessory => copyWith(accessory: i),
    // A pose in other clothes gives way to one picked to match.
    AvatarPart.outfit => copyWith(
      outfit: i,
      pose: switch (AvatarLook.outfitWornBy(pose)) {
        0 => pose,
        final worn => worn == i ? pose : 0,
      },
    ),
    AvatarPart.pose => copyWith(
      pose: i,
      outfit: switch (AvatarLook.outfitWornBy(i)) {
        0 => wornOutfit,
        final worn => worn,
      },
    ),
    AvatarPart.skin => copyWith(skin: i),
    AvatarPart.ink => copyWith(ink: i),
    AvatarPart.background => copyWith(background: i),
    AvatarPart.pattern => copyWith(pattern: i),
  };
}
