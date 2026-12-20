import 'package:material_ui/material_ui.dart';
import 'package:nnipa_avatar/src/models/nnipa.dart';
import 'package:nnipa_avatar/src/models/nnipa_atom.dart';
import 'package:nnipa_avatar/src/widgets/nnipa_image.dart';
import 'package:nnipa_avatar/src/theme.dart';

/// A profile picture-sized avatar of a [Nnipa].
class NnipaAvatar extends StatelessWidget {
  /// Creates a new instance of [NnipaAvatar] based on a [Nnipa].
  NnipaAvatar.fromNnipa({
    Key? key,
    required Nnipa nnipa,
    Color? backgroundColor,
    NnipaColors? colors,
    Clip? clipBehavior,
    double? size,
  }) : this.fromAtoms(
         key: key,
         face: nnipa.face,
         head: nnipa.head,
         accessory: nnipa.accessory,
         facialHair: nnipa.facialHair,
         backgroundColor: backgroundColor,
         colors: colors,
         clipBehavior: clipBehavior,
         size: size,
       );

  /// Creates a new instance of [NnipaAvatar] based on individual [NnipaAtom]s.
  const NnipaAvatar.fromAtoms({
    super.key,
    required this.face,
    required this.head,
    required this.facialHair,
    required this.accessory,
    this.backgroundColor,
    this.colors,
    Clip? clipBehavior,
    double? size,
  }) : assert(size == null || size <= 256, 'Size cannot be greater than 256'),
       clipBehavior = clipBehavior ?? Clip.antiAlias,
       size = size ?? defaultSize;

  /// The default size of a [NnipaAvatar].
  /// Is used to scale the image if other sizes are required.
  static const double defaultSize = 64;

  /// Atom for a face
  final NnipaAtom face;

  /// Atom for a head
  final NnipaAtom head;

  /// Atom for facial hair
  final NnipaAtom facialHair;

  /// Atom for an accessory
  final NnipaAtom accessory;

  /// The size of the image
  final double size;

  /// Indicates if the image is clipped when atom is drawn outside view box.
  final Clip clipBehavior;

  /// The color of the [NnipaAvatar].
  final Color? backgroundColor;

  /// Skin and ink; without them the art shows its white and black.
  final NnipaColors? colors;

  @override
  Widget build(BuildContext context) {
    return SizedBox(
      height: size,
      width: size,
      child: AnimatedContainer(
        duration: NnipaTheme.of(context).animationDuration,
        decoration: BoxDecoration(
          shape: BoxShape.circle,
          color: backgroundColor ?? Theme.of(context).colorScheme.surface,
        ),
        child: CircleAvatar(
          radius: size / 2,
          backgroundColor: Colors.transparent,
          child: Padding(
            padding: EdgeInsets.all(size * 0.04),
            child: Stack(
              clipBehavior: Clip.none,
              children: [
                NnipaImage(atom: head, size: size * 0.92, colors: colors),
                for (final atom in [face, facialHair, accessory])
                  NnipaImage(
                    atom: atom,
                    size: size * 0.92,
                    // Ink only, so eyes and teeth stay white.
                    colors: NnipaColors(ink: colors?.ink),
                  ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
