/// How a full-body avatar moves. Every move but [still] blinks, and ends up
/// back at [idle]. With animations disabled on the device, all of them are
/// [still].
enum AvatarMove {
  /// A picture: nothing moves.
  still,

  /// Breathes, blinks and, with nothing else on its face, smiles now and
  /// then.
  idle,

  /// A few happy hops.
  hop,

  /// Head and shoulders sink, and stay there.
  droop,

  /// Dances for [danceTime]. Which dance depends on the avatar, so it's
  /// always the same one for the same look.
  dance;

  static const Duration danceTime = Duration(seconds: 10);
}
