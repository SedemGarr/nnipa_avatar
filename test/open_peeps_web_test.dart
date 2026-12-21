// Run in a browser too: flutter test --platform chrome test/open_peeps_web_test.dart
import 'dart:math';

import 'package:flutter_test/flutter_test.dart';
import 'package:nnipa_avatar/nnipa_avatar.dart';

const _base = AvatarLook(head: 0, face: 0, facialHair: 0, accessory: 0);

void main() {
  // Numbers past 32 bits, where shifts differ between the web and the VM.
  test('open_peeps_avatar numbers read the same on every platform', () {
    final look = AvatarLook.from(202179073 + 0x100000000 * (3 + 8 * 2));
    final small = AvatarLook.from(202179073);

    expect(look.head, small.head);
    expect(look.face, small.face);
    expect(look.ink, 2);
  });

  test('peep codes survive a round trip on every platform', () {
    for (var i = 0; i < 100; i++) {
      final peep = _base.shuffled(Random(i)).peepCode;
      final back = AvatarLook.from(peep);
      expect(AvatarLook.from(back.peepCode), back, reason: '$peep');
    }
  });
}
