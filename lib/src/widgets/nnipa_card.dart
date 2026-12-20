import 'package:material_ui/material_ui.dart';
import 'package:nnipa_avatar/src/avatar_look.dart';
import 'package:nnipa_avatar/src/avatar_move.dart';
import 'package:nnipa_avatar/src/theme.dart';
import 'package:nnipa_avatar/src/widgets/nnipa_mover.dart';
import 'package:nnipa_avatar/src/widgets/nnipa_semantics.dart';

/// The full-body avatar on a card, in its pose, with an optional caption.
class NnipaCard extends StatelessWidget {
  /// The encoded [AvatarLook].
  final String avatar;
  final double width;
  final AvatarMood mood;

  /// How it moves; a still picture unless you say.
  final AvatarMove move;
  final Widget? caption;

  /// What screen readers say for the avatar. Without one it's decorative
  /// (the [caption] is still read).
  final String? semanticLabel;

  const NnipaCard({
    super.key,
    required this.avatar,
    this.width = 180,
    this.mood = AvatarMood.neutral,
    this.move = AvatarMove.still,
    this.caption,
    this.semanticLabel,
  });

  @override
  Widget build(BuildContext context) {
    final theme = NnipaTheme.of(context);
    final look = AvatarLook.parse(avatar);
    final pad = width * 0.06;
    return Container(
      width: width,
      padding: EdgeInsets.fromLTRB(pad, pad, pad, pad * 1.4),
      decoration: BoxDecoration(
        color: theme.card,
        borderRadius: BorderRadius.circular(8),
        border: Border.all(color: theme.ink, width: 2),
      ),
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          nnipaSemantics(
            label: semanticLabel,
            child: NnipaPortrait(
              look: look,
              seed: look.seed,
              mood: mood,
              move: move,
              width: width,
            ),
          ),
          if (caption != null) ...[SizedBox(height: pad), caption!],
        ],
      ),
    );
  }
}

/// The full-body figure on its background and pattern, for card layouts.
class NnipaPortrait extends StatelessWidget {
  final AvatarLook look;

  /// Picks the classic background; usually [AvatarLook.seed].
  final int seed;
  final AvatarMood mood;
  final AvatarMove move;

  /// The card's width; sets the inner padding.
  final double width;

  const NnipaPortrait({
    super.key,
    required this.look,
    required this.seed,
    required this.width,
    this.mood = AvatarMood.neutral,
    this.move = AvatarMove.still,
  });

  @override
  Widget build(BuildContext context) {
    return AspectRatio(
      aspectRatio: 0.82,
      child: ClipRRect(
        borderRadius: BorderRadius.circular(3),
        child: CustomPaint(
          painter: AvatarPatternPainter(
            color: avatarBackground(context, look, seed),
            pattern: look.pattern,
          ),
          child: Padding(
            padding: EdgeInsets.all(width * 0.05),
            child: FittedBox(
              child: NnipaMover(look: look, mood: mood, move: move),
            ),
          ),
        ),
      ),
    );
  }
}
