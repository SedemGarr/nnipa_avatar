import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:nnipa_avatar/nnipa_avatar.dart';

int _pose(String name) => Pose.atoms.indexWhere((a) => a.name == name) + 1;

const _base = AvatarLook(head: 0, face: 0, facialHair: 0, accessory: 0);

void main() {
  Widget app(Widget child, {bool still = false}) => MaterialApp(
    home: MediaQuery(
      data: MediaQueryData(disableAnimations: still),
      child: Scaffold(body: Center(child: child)),
    ),
  );

  NnipaFigure figure(WidgetTester tester) =>
      tester.widget<NnipaFigure>(find.byType(NnipaFigure));

  test('moves start and end where idling is, with no jumps', () {
    for (final pose in ['tee', 'standing', 'wheelchair', 'plastic_chair']) {
      for (var code = 0; code < 3; code++) {
        final look = _base.copyWith(pose: _pose(pose).clamp(1, 99), head: code);
        for (final move in [AvatarMove.hop, AvatarMove.dance]) {
          var last = NnipaStance.at(move, 0, look);
          expect(last.shift.distance, lessThan(1));
          for (var t = 0.0; t < 11; t += 1 / 60) {
            final now = NnipaStance.at(move, t, look);
            final reason = '$move $pose at $t';
            expect(
              (now.shift - last.shift).distance,
              lessThan(20),
              reason: reason,
            );
            expect((now.nod - last.nod).abs(), lessThan(0.05), reason: reason);
            expect((now.size - last.size).abs(), lessThan(0.05));
            last = now;
          }
          expect(last.shift, Offset.zero, reason: 'back to idling');
          expect(last.turn, 1);
        }
      }
    }
  });

  test('seats stay on the ground and never spin', () {
    for (final pose in ['wheelchair', 'plastic_chair', 'kente_seated']) {
      final look = _base.copyWith(pose: _pose(pose));
      for (var t = 0.0; t < 10; t += 0.05) {
        for (final move in [AvatarMove.hop, AvatarMove.dance]) {
          final stance = NnipaStance.at(move, t, look);
          expect((stance.shift.dy, stance.turn), (0, 1));
        }
      }
    }
  });

  testWidgets('a moving card blinks, smiles, and keeps its face between', (
    tester,
  ) async {
    await tester.pumpWidget(
      app(NnipaCard(avatar: _base.code, move: AvatarMove.idle)),
    );
    var blinks = 0, smiles = 0, plain = 0;
    for (var i = 0; i < 600; i++) {
      await tester.pump(const Duration(milliseconds: 50));
      final f = figure(tester);
      if (f.eyesShut) blinks++;
      f.mood == AvatarMood.happy ? smiles++ : plain++;
    }
    expect(blinks, greaterThan(4));
    expect(smiles, greaterThan(20));
    expect(plain, greaterThan(smiles));
  });

  testWidgets('a still card, or one with animations off, schedules nothing', (
    tester,
  ) async {
    for (final (move, off) in [
      (AvatarMove.still, false),
      (AvatarMove.dance, true),
    ]) {
      await tester.pumpWidget(
        app(
          NnipaCard(key: UniqueKey(), avatar: _base.code, move: move),
          still: off,
        ),
      );
      await tester.pumpAndSettle();
      expect(figure(tester).stance!.value, NnipaStance.rest);
    }
  });

  testWidgets('changing the move starts the new one', (tester) async {
    Widget card(AvatarMove move) =>
        app(NnipaCard(avatar: _base.code, move: move));
    await tester.pumpWidget(card(AvatarMove.idle));
    await tester.pump(const Duration(seconds: 20));
    await tester.pumpWidget(card(AvatarMove.droop));
    await tester.pump();
    await tester.pump(const Duration(seconds: 2));
    expect(figure(tester).stance!.value.nod, greaterThan(0.1));
    await tester.pumpWidget(card(AvatarMove.still));
    expect(figure(tester).stance!.value, NnipaStance.rest);
    expect(tester.hasRunningAnimations, isFalse);
  });
}
