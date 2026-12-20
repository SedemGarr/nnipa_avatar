/// One SVG part: `assets/nnipa/<directoryName>/<name>.svg`.
///
/// Sizes are the SVG's canvas; head parts all share the default one (see
/// `NnipaAnchors`).
class NnipaAtom {
  final String name;
  final String directoryName;
  final double imageHeight;
  final double imageWidth;

  const NnipaAtom({
    required this.name,
    required this.directoryName,
    this.imageHeight = 600,
    this.imageWidth = 600,
  });

  /// Nothing to draw, e.g. no facial hair.
  bool get isNone => name == 'none';

  /// Creates a [NnipaAtom] instance from a json object.
  factory NnipaAtom.fromJson(Map<String, dynamic> json) => NnipaAtom(
    name: json['name'] as String,
    directoryName: json['directoryName'] as String,
    imageHeight: (json['imageHeight'] as num).toDouble(),
    imageWidth: (json['imageWidth'] as num).toDouble(),
  );

  /// Converts the instance to a json object.
  Map<String, dynamic> toJson() => {
    'name': name,
    'directoryName': directoryName,
    'imageHeight': imageHeight,
    'imageWidth': imageWidth,
  };

  /// Returns a copy of this instance with the given fields replaced.
  NnipaAtom copyWith({
    String? name,
    String? directoryName,
    double? imageHeight,
    double? imageWidth,
  }) => NnipaAtom(
    name: name ?? this.name,
    directoryName: directoryName ?? this.directoryName,
    imageHeight: imageHeight ?? this.imageHeight,
    imageWidth: imageWidth ?? this.imageWidth,
  );

  @override
  bool operator ==(Object other) =>
      identical(this, other) ||
      other is NnipaAtom &&
          runtimeType == other.runtimeType &&
          name == other.name &&
          directoryName == other.directoryName &&
          imageHeight == other.imageHeight &&
          imageWidth == other.imageWidth;

  @override
  int get hashCode => Object.hash(name, directoryName, imageHeight, imageWidth);

  @override
  String toString() =>
      'NnipaAtom(name: $name, directoryName: $directoryName, '
      'imageHeight: $imageHeight, imageWidth: $imageWidth)';
}
