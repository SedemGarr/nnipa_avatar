import 'dart:math';

import 'package:flutter/foundation.dart';
import 'package:material_ui/material_ui.dart';
import 'package:nnipa_avatar/src/avatar_look.dart';
import 'package:nnipa_avatar/src/atoms/anchors.dart';
import 'package:nnipa_avatar/src/models/nnipa_atom.dart';
import 'package:nnipa_avatar/src/widgets/nnipa_image.dart';
import 'package:nnipa_avatar/src/widgets/nnipa_semantics.dart';
import 'package:nnipa_avatar/src/widgets/nnipa_stance.dart';

/// A whole avatar: the player's head placed on a body.
///
/// [fullBody] uses the look's pose (head to toe); otherwise the bust outfit
/// (head and shoulders). The body is placed by its neck (see [NnipaAnchors])
/// and drawn underneath, so the neck tucks behind the face.
///
/// Laid out at a fixed base scale; wrap in a [FittedBox] to size it.
class NnipaFigure extends StatelessWidget {
  final AvatarLook look;
  final AvatarMood mood;
  final bool fullBody;

  /// Closes the eyes and leaves the rest of the face as it is. Faces whose
  /// eyes aren't round dots, such as a wink or hearts, don't blink.
  final bool eyesShut;

  /// Moves the figure. Changes only repaint it, so it can run every frame;
  /// `NnipaMover` drives it.
  final ValueListenable<NnipaStance>? stance;

  /// What screen readers say. Without one the figure is decorative.
  final String? semanticLabel;

  const NnipaFigure({
    super.key,
    required this.look,
    this.mood = AvatarMood.neutral,
    this.fullBody = false,
    this.eyesShut = false,
    this.stance,
    this.semanticLabel,
  });

  /// Head canvas size at the base scale.
  static const double _headSize = 64;

  @override
  Widget build(BuildContext context) {
    final fill = NnipaColors(fill: look.skinColor, ink: look.inkColor);
    final inkOnly = NnipaColors(ink: look.inkColor);

    final bodyAtom = fullBody ? look.poseAtom : look.outfitAtom;

    const k = _headSize / NnipaAnchors.headCanvas;
    final body =
        (NnipaAnchors.headNeck - NnipaAnchors.bodyNeck(bodyAtom.imageWidth)) *
        k;
    final left = min(0.0, body.dx);
    final right = max(_headSize, body.dx + bodyAtom.imageWidth * k);
    final bottom = max(_headSize, body.dy + bodyAtom.imageHeight * k);

    final neck = NnipaAnchors.headNeck * k - Offset(left, 0);
    final feet = Offset(neck.dx, bottom);
    final stance = this.stance;

    /// [child] in its own layer, so moving it doesn't redraw its art.
    Widget moved(Matrix4 Function(NnipaStance stance) matrix, Widget child) =>
        stance == null
        ? child
        : ValueListenableBuilder(
            valueListenable: stance,
            builder: (context, stance, child) =>
                Transform(transform: matrix(stance), child: child),
            child: RepaintBoundary(child: child),
          );

    return nnipaSemantics(
      label: semanticLabel,
      child: SizedBox(
        width: right - left,
        height: bottom,
        child: moved(
          (stance) => stance.bodyMatrix(feet, k),
          Stack(
            clipBehavior: Clip.none,
            children: [
              Positioned(
                left: body.dx - left,
                top: body.dy,
                child: NnipaImage(
                  atom: bodyAtom,
                  size: _headSize,
                  colors: fill,
                ),
              ),
              Positioned.fill(
                child: moved(
                  (stance) => stance.headMatrix(neck, k),
                  Stack(
                    clipBehavior: Clip.none,
                    children: [
                      Positioned(
                        left: -left,
                        top: 0,
                        child: NnipaHead(
                          look: look,
                          mood: mood,
                          eyesShut: eyesShut,
                          size: _headSize,
                          skin: fill,
                          ink: inkOnly,
                        ),
                      ),
                    ],
                  ),
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

/// Head, face, facial hair and accessory, stacked on their shared canvas.
class NnipaHead extends StatelessWidget {
  final AvatarLook look;
  final AvatarMood mood;

  /// See [NnipaFigure.eyesShut].
  final bool eyesShut;
  final double size;
  final NnipaColors skin;
  final NnipaColors ink;

  const NnipaHead({
    super.key,
    required this.look,
    required this.mood,
    this.eyesShut = false,
    required this.size,
    required this.skin,
    required this.ink,
  });

  @override
  Widget build(BuildContext context) {
    final nnipa = look.nnipa;
    // A blink closes the player's own eyes, if they're the kind that can.
    final own = look.faceFor(AvatarMood.neutral);
    final face = mood == AvatarMood.blink && _Lids.fit(own)
        ? own
        : look.faceFor(mood);
    final shut = (eyesShut || mood == AvatarMood.blink) && _Lids.fit(face);
    return SizedBox.square(
      dimension: size,
      child: Stack(
        clipBehavior: Clip.none,
        children: [
          NnipaImage(atom: nnipa.head, size: size, colors: skin),
          // Ink only, so eyes and teeth stay white.
          NnipaImage(atom: face, size: size, colors: ink),
          if (shut)
            CustomPaint(
              size: Size.square(size),
              painter: _Lids(look.skinColor, look.inkColor),
            ),
          for (final atom in [nnipa.facialHair, nnipa.accessory])
            NnipaImage(atom: atom, size: size, colors: ink),
        ],
      ),
    );
  }
}

/// Closed eyelids over a face's round eyes.
class _Lids extends CustomPainter {
  final Color skin;
  final Color ink;

  const _Lids(this.skin, this.ink);

  /// Faces with round eyes in the usual place.
  static const Set<String> _faces = {
    'smile', 'grin', 'sad', 'smug', 'thinking', 'angry', 'glam', 'wise', //
    'gap_tooth', 'gold_tooth', 'dimples', 'freckles', 'bored', 'whistling',
    'plum_lips', 'worried', 'determined',
  };

  static bool fit(NnipaAtom face) => _faces.contains(face.name);

  @override
  void paint(Canvas canvas, Size size) {
    canvas.scale(size.width / NnipaAnchors.headCanvas);
    final cover = Paint()..color = skin;
    final lash = Paint()
      ..color = ink
      ..style = PaintingStyle.stroke
      ..strokeWidth = 10
      ..strokeCap = StrokeCap.round;
    for (final x in const [250.0, 350.0]) {
      // Between the eyebrows and the nose.
      canvas
        ..drawOval(
          Rect.fromCenter(center: Offset(x + 2, 295.5), width: 56, height: 37),
          cover,
        )
        ..drawPath(
          Path()
            ..moveTo(x - 18, 294)
            ..quadraticBezierTo(x, 310, x + 18, 294),
          lash,
        );
    }
  }

  @override
  bool shouldRepaint(_Lids old) => old.skin != skin || old.ink != ink;
}
