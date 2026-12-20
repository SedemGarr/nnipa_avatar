import 'package:nnipa_avatar/src/models/nnipa_atom.dart';

/// The four head parts of an avatar. *Nnipa* is Twi for a person, or people.
class Nnipa {
  final NnipaAtom head;
  final NnipaAtom face;
  final NnipaAtom facialHair;
  final NnipaAtom accessory;

  const Nnipa({
    required this.head,
    required this.face,
    required this.facialHair,
    required this.accessory,
  });

  /// Creates a [Nnipa] instance from a json object.
  factory Nnipa.fromJson(Map<String, dynamic> json) => Nnipa(
    head: NnipaAtom.fromJson(json['head'] as Map<String, dynamic>),
    face: NnipaAtom.fromJson(json['face'] as Map<String, dynamic>),
    facialHair: NnipaAtom.fromJson(json['facialHair'] as Map<String, dynamic>),
    accessory: NnipaAtom.fromJson(json['accessory'] as Map<String, dynamic>),
  );

  /// Converts the instance to a json object.
  Map<String, dynamic> toJson() => {
    'head': head.toJson(),
    'face': face.toJson(),
    'facialHair': facialHair.toJson(),
    'accessory': accessory.toJson(),
  };

  /// Returns a copy of this instance with the given fields replaced.
  Nnipa copyWith({
    NnipaAtom? head,
    NnipaAtom? face,
    NnipaAtom? facialHair,
    NnipaAtom? accessory,
  }) => Nnipa(
    head: head ?? this.head,
    face: face ?? this.face,
    facialHair: facialHair ?? this.facialHair,
    accessory: accessory ?? this.accessory,
  );

  @override
  bool operator ==(Object other) =>
      identical(this, other) ||
      other is Nnipa &&
          runtimeType == other.runtimeType &&
          head == other.head &&
          face == other.face &&
          facialHair == other.facialHair &&
          accessory == other.accessory;

  @override
  int get hashCode => Object.hash(head, face, facialHair, accessory);

  @override
  String toString() =>
      'Nnipa(head: $head, face: $face, facialHair: $facialHair, accessory: $accessory)';
}
