import 'dart:math';

import 'package:flutter/scheduler.dart';
import 'package:flutter/widgets.dart';
import 'package:nnipa_avatar/src/avatar_look.dart';
import 'package:nnipa_avatar/src/avatar_move.dart';
import 'package:nnipa_avatar/src/widgets/nnipa_figure.dart';
import 'package:nnipa_avatar/src/widgets/nnipa_stance.dart';

/// A full-body [NnipaFigure] that moves (see [AvatarMove]).
///
/// [NnipaCard] has one; use it directly to put a moving figure in a frame of
/// your own. A new [move], or a new key, starts the move from the beginning.
/// It stops with its tickers, and stays still when animations are disabled.
class NnipaMover extends StatefulWidget {
  final AvatarLook look;
  final AvatarMood mood;
  final AvatarMove move;

  const NnipaMover({
    super.key,
    required this.look,
    this.mood = AvatarMood.neutral,
    this.move = AvatarMove.idle,
  });

  @override
  State<NnipaMover> createState() => _NnipaMoverState();
}

class _NnipaMoverState extends State<NnipaMover>
    with SingleTickerProviderStateMixin {
  static final Random _rng = Random();

  final _stance = ValueNotifier(NnipaStance.rest);
  late final Ticker _ticker = createTicker(_tick);

  /// Seconds into the move that each next happens.
  double _blinkAt = 0, _smileAt = 0;
  bool _eyesShut = false, _smiling = false;

  static const double _blinkTime = 0.13, _smileTime = 1.6;

  static double _between(double from, double to) =>
      from + _rng.nextDouble() * (to - from);

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    _startOrStop();
  }

  @override
  void didUpdateWidget(NnipaMover old) {
    super.didUpdateWidget(old);
    if (old.move != widget.move) {
      _ticker.stop();
      _startOrStop();
    }
  }

  void _startOrStop() {
    final moves =
        widget.move != AvatarMove.still &&
        !(MediaQuery.maybeDisableAnimationsOf(context) ?? false);
    if (moves && _ticker.isActive) return;
    _ticker.stop();
    _eyesShut = _smiling = false;
    _stance.value = NnipaStance.rest;
    if (!moves) return;
    _blinkAt = _between(0.8, 3);
    _smileAt = _between(4, 8);
    _ticker.start();
  }

  void _tick(Duration elapsed) {
    final t = elapsed.inMicroseconds / Duration.microsecondsPerSecond;
    _stance.value = NnipaStance.at(widget.move, t, widget.look);

    if (t > _blinkAt + _blinkTime) _blinkAt = t + _between(2.2, 5.5);
    if (t > _smileAt + _smileTime) _smileAt = t + _between(7, 13);
    final eyesShut = t >= _blinkAt;
    final smiling = t >= _smileAt;
    // The face is only rebuilt when it changes.
    if (eyesShut == _eyesShut && smiling == _smiling) return;
    setState(() {
      _eyesShut = eyesShut;
      _smiling = smiling;
    });
  }

  @override
  void dispose() {
    _ticker.dispose();
    _stance.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => RepaintBoundary(
    child: NnipaFigure(
      look: widget.look,
      mood: _smiling && widget.mood == AvatarMood.neutral
          ? AvatarMood.happy
          : widget.mood,
      eyesShut: _eyesShut,
      fullBody: true,
      stance: _stance,
    ),
  );
}
