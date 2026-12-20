import 'package:material_ui/material_ui.dart';
import 'package:flutter_svg/flutter_svg.dart';
import 'package:nnipa_avatar/src/atoms/anchors.dart';
import 'package:nnipa_avatar/src/models/nnipa_atom.dart';

/// Package the avatar SVGs ship in.
const String nnipaPackage = 'nnipa_avatar';

/// Draws one [NnipaAtom], scaled so a 600-unit head canvas is [size] wide.
class NnipaImage extends StatelessWidget {
  const NnipaImage({
    super.key,
    required this.atom,
    required this.size,
    this.color,
    this.colors,
  });

  final Color? color;

  /// Recolours the art's skin and ink (see [NnipaColors]).
  final NnipaColors? colors;

  /// The atom which will be rendered
  final NnipaAtom atom;

  /// The size of a head canvas in pixels. Every part is drawn at this same
  /// scale, so bodies come out larger.
  final double size;

  @override
  Widget build(BuildContext context) {
    if (atom.isNone) {
      return const SizedBox.shrink();
    }

    final scale = size / NnipaAnchors.headCanvas;
    return SvgPicture(
      SvgAssetLoader(
        'assets/nnipa/${atom.directoryName}/${atom.name}.svg',
        packageName: nnipaPackage,
        colorMapper: colors,
      ),
      width: atom.imageWidth * scale,
      height: atom.imageHeight * scale,
      allowDrawingOutsideViewBox: true,
      clipBehavior: Clip.none,
      colorFilter: color != null
          ? ColorFilter.mode(color!, BlendMode.srcIn)
          : null,
    );
  }
}

/// Swaps the art's two stand-in colours: pure white is skin and pure black is
/// ink (lines and hair). Every other colour is drawn as it is, so white cloth
/// just needs an off-white such as #FAFAFA. Immutable with value equality, so
/// parsed pictures are cached per colour combination.
@immutable
class NnipaColors extends ColorMapper {
  final Color? fill;
  final Color? ink;

  const NnipaColors({this.fill, this.ink});

  static const Color _white = Color(0xFFFFFFFF);
  static const Color _black = Color(0xFF000000);

  @override
  Color substitute(
    String? id,
    String elementName,
    String attributeName,
    Color color,
  ) {
    if (fill != null && color == _white) return fill!;
    if (ink != null && color == _black) return ink!;
    return color;
  }

  @override
  bool operator ==(Object other) =>
      other is NnipaColors && other.fill == fill && other.ink == ink;

  @override
  int get hashCode => Object.hash(fill, ink);
}
