import 'dart:math';

import 'package:flutter/widgets.dart';
import 'package:nnipa_avatar/src/avatar_look.dart';
import 'package:nnipa_avatar/src/avatar_move.dart';

/// Where a figure is at one moment of a move: the whole body turns about its
/// feet and the head about its neck. Distances are in SVG units, angles in
/// radians.
@immutable
class NnipaStance {
  /// Moves the whole figure; negative y is up.
  final Offset shift;

  /// Tips the figure over, about its feet.
  final double lean;

  /// Pushes the shoulders to one side while the feet stay.
  final double sway;

  /// The figure's height, keeping roughly the same bulk.
  final double stretch;

  /// Its size: smaller makes room on the card for big moves.
  final double size;

  /// 1 faces front and -1 back, like a turning paper doll.
  final double turn;

  /// Tips the head, about the neck.
  final double nod;

  /// Moves the head on its neck.
  final Offset head;

  const NnipaStance({
    this.shift = Offset.zero,
    this.lean = 0,
    this.sway = 0,
    this.stretch = 1,
    this.size = 1,
    this.turn = 1,
    this.nod = 0,
    this.head = Offset.zero,
  });

  static const NnipaStance rest = NnipaStance();

  static NnipaStance lerp(NnipaStance a, NnipaStance b, double t) {
    double mix(double a, double b) => a + (b - a) * t;
    return NnipaStance(
      shift: Offset.lerp(a.shift, b.shift, t)!,
      lean: mix(a.lean, b.lean),
      sway: mix(a.sway, b.sway),
      stretch: mix(a.stretch, b.stretch),
      size: mix(a.size, b.size),
      turn: mix(a.turn, b.turn),
      nod: mix(a.nod, b.nod),
      head: Offset.lerp(a.head, b.head, t)!,
    );
  }

  /// The body's transform, with its feet at [feet] and [k] pixels to a unit.
  Matrix4 bodyMatrix(Offset feet, double k) {
    // Edge on, a paper doll would vanish.
    final across = turn.abs() < 0.06 ? (turn < 0 ? -0.06 : 0.06) : turn;
    return Matrix4.identity()
      ..translateByDouble(feet.dx + shift.dx * k, feet.dy + shift.dy * k, 0, 1)
      ..rotateZ(lean)
      ..multiply(Matrix4.skewX(sway))
      ..scaleByDouble(across * size / sqrt(stretch), size * stretch, 1, 1)
      ..translateByDouble(-feet.dx, -feet.dy, 0, 1);
  }

  /// The head's transform within the body's, with the neck at [neck].
  Matrix4 headMatrix(Offset neck, double k) => Matrix4.identity()
    ..translateByDouble(neck.dx + head.dx * k, neck.dy + head.dy * k, 0, 1)
    ..rotateZ(nod)
    ..translateByDouble(-neck.dx, -neck.dy, 0, 1);

  /// The stance [t] seconds into [move] for [look].
  factory NnipaStance.at(AvatarMove move, double t, AvatarLook look) {
    if (move == AvatarMove.still) return rest;
    final pose = look.poseAtom;
    final seat = pose.directoryName.endsWith('wheelchair')
        ? _Seat.wheels
        : pose.directoryName.endsWith('sitting')
        ? _Seat.chair
        : _Seat.none;
    final idle = _idle(t);
    final length = lengthOf(move);
    if (length != null && t >= length) return idle;
    final moving = switch (move) {
      AvatarMove.hop => _hop(t, seat),
      AvatarMove.droop => _droop(t),
      AvatarMove.dance => _dance(t, seat, look.seed % 3),
      _ => idle,
    };
    // In and out of the move, rather than a jump.
    final into = _ease(t / (move == AvatarMove.droop ? 0.8 : 0.25));
    final out = length == null ? 1.0 : _ease((length - t) / 0.35);
    return lerp(idle, moving, min(into, out));
  }

  /// How many seconds [move] lasts, or null if it stays.
  static double? lengthOf(AvatarMove move) => switch (move) {
    AvatarMove.hop => _hopTime * 3,
    AvatarMove.dance =>
      AvatarMove.danceTime.inMilliseconds / Duration.millisecondsPerSecond,
    _ => null,
  };

  static const double _hopTime = 0.44;

  /// Highlife pace: a bit under two beats a second.
  static const double _beat = 0.52;

  /// Leaves room over the head for a hop.
  static const double _roomy = 0.92;

  static double _ease(double t) =>
      Curves.easeInOut.transform(t.clamp(0.0, 1.0));

  static NnipaStance _idle(double t) => NnipaStance(
    stretch: 1 + 0.010 * sin(2 * pi * t / 3.6),
    nod: 0.022 * sin(2 * pi * t / 5.3),
  );

  static NnipaStance _droop(double t) => NnipaStance(
    stretch: 0.97 + 0.008 * sin(2 * pi * t / 4.6),
    nod: 0.17 + 0.02 * sin(2 * pi * t / 4.6),
    head: const Offset(8, 18),
  );

  static NnipaStance _hop(double t, _Seat seat) {
    final up = sin(pi * t / _hopTime).abs();
    final side = sin(pi * t / _hopTime);
    if (seat != _Seat.none) {
      // Up and down in the seat, which stays put.
      return NnipaStance(
        stretch: 1 + 0.025 * up,
        lean: seat == _Seat.wheels ? 0.03 * side : 0,
        nod: 0.12 * side,
        head: Offset(0, -10 * up),
      );
    }
    return NnipaStance(
      shift: Offset(0, -85 * up),
      stretch: 0.94 + 0.08 * up,
      size: _roomy,
      nod: 0.06 * side,
    );
  }

  static NnipaStance _dance(double t, _Seat seat, int which) {
    final beats = t / _beat;
    final side = sin(pi * beats);
    final slow = sin(pi * beats / 2);
    final up = side.abs();
    switch (seat) {
      case _Seat.wheels:
        // Rolls from side to side, tipping back as it goes.
        return NnipaStance(
          shift: Offset(60 * slow, 0),
          lean: 0.05 * cos(pi * beats / 2),
          size: _roomy,
          nod: 0.13 * side,
        );
      case _Seat.chair:
        return NnipaStance(
          stretch: 1 - 0.02 * up,
          sway: 0.03 * slow,
          nod: 0.17 * side,
          head: Offset(10 * side, -10 * up),
        );
      case _Seat.none:
        break;
    }
    // Every eighth beat comes round on a turn.
    final turning = ((beats % 8) - 6) / 2;
    final turn = turning <= 0 ? 1.0 : cos(2 * pi * _ease(turning));
    return switch (which) {
      // Step to the side, and back.
      0 => NnipaStance(
        shift: Offset(75 * side, -28 * up),
        lean: 0.05 * side,
        sway: 0.08 * side,
        size: _roomy,
        turn: turn,
        nod: 0.11 * sin(pi * beats + 0.6),
      ),
      // Bounce, leaning one way and then the other.
      1 => NnipaStance(
        shift: Offset(25 * slow, -55 * up),
        lean: 0.10 * slow,
        stretch: 0.94 + 0.07 * up,
        size: _roomy,
        turn: turn,
        nod: -0.14 * slow,
      ),
      // Hips one way, head the other.
      _ => NnipaStance(
        shift: Offset(-35 * side, -14 * up),
        sway: 0.14 * side,
        stretch: 1 - 0.04 * up,
        size: _roomy,
        turn: turn,
        nod: -0.16 * side,
      ),
    };
  }
}

/// What the pose sits on. Seats don't hop.
enum _Seat { none, chair, wheels }
