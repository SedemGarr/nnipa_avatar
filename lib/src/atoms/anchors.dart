import 'dart:ui';

/// The template all art is drawn on, in SVG units. Every part uses the same
/// scale, and any head fits any body because necks are always in the same
/// place:
///
/// - Head, face, facial hair and accessory: one shared 600x600 canvas, with
///   the face centred on x = 300, its crown near y = 150 and chin at y = 450.
/// - Bodies and poses: any canvas size, with the neck centred horizontally
///   and starting at the top edge.
class NnipaAnchors {
  const NnipaAnchors._();

  /// Side of the shared head canvas.
  static const double headCanvas = 600;

  /// Where the neck meets the head, just behind the chin.
  static const Offset headNeck = Offset(300, 430);

  /// The same point on a body canvas [width] wide. The neck above it hides
  /// behind the face; raise the 75 for a shorter neck on every body.
  static Offset bodyNeck(double width) => Offset(width / 2, 75);
}
