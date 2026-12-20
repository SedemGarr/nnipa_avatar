// New items go at the END: saved avatars store an item's position, so
// reordering or removing one changes every avatar that uses it.

import 'package:nnipa_avatar/src/models/nnipa_atom.dart';

class Face {
  const Face._();

  static const List<NnipaAtom> atoms = [
    NnipaAtom(name: 'smile', directoryName: 'face'),
    NnipaAtom(name: 'grin', directoryName: 'face'),
    NnipaAtom(name: 'laugh', directoryName: 'face'),
    NnipaAtom(name: 'sad', directoryName: 'face'),
    NnipaAtom(name: 'shocked', directoryName: 'face'),
    NnipaAtom(name: 'smug', directoryName: 'face'),
    NnipaAtom(name: 'thinking', directoryName: 'face'),
    NnipaAtom(name: 'eyes_closed', directoryName: 'face'),
    NnipaAtom(name: 'wink', directoryName: 'face'),
    NnipaAtom(name: 'angry', directoryName: 'face'),
    NnipaAtom(name: 'tongue_out', directoryName: 'face'),
    NnipaAtom(name: 'kiss', directoryName: 'face'),
    NnipaAtom(name: 'glam', directoryName: 'face'),
    NnipaAtom(name: 'wise', directoryName: 'face'),
    NnipaAtom(name: 'side_eye', directoryName: 'face'),
    NnipaAtom(name: 'crying', directoryName: 'face'),
    NnipaAtom(name: 'joy_tears', directoryName: 'face'),
    NnipaAtom(name: 'heart_eyes', directoryName: 'face'),
    NnipaAtom(name: 'star_eyes', directoryName: 'face'),
    NnipaAtom(name: 'sleepy', directoryName: 'face'),
    NnipaAtom(name: 'gap_tooth', directoryName: 'face'),
    NnipaAtom(name: 'gold_tooth', directoryName: 'face'),
    NnipaAtom(name: 'dimples', directoryName: 'face'),
    NnipaAtom(name: 'freckles', directoryName: 'face'),
    NnipaAtom(name: 'bored', directoryName: 'face'),
    NnipaAtom(name: 'whistling', directoryName: 'face'),
    NnipaAtom(name: 'big_laugh', directoryName: 'face'),
    NnipaAtom(name: 'plum_lips', directoryName: 'face'),
    NnipaAtom(name: 'worried', directoryName: 'face'),
    NnipaAtom(name: 'determined', directoryName: 'face'),
    NnipaAtom(name: 'shy', directoryName: 'face'),
    NnipaAtom(name: 'yawn', directoryName: 'face'),
    NnipaAtom(name: 'dizzy', directoryName: 'face'),
    NnipaAtom(name: 'pout', directoryName: 'face'),
    NnipaAtom(name: 'raised_brow', directoryName: 'face'),
    NnipaAtom(name: 'grimace', directoryName: 'face'),
    NnipaAtom(name: 'nervous_laugh', directoryName: 'face'),
    NnipaAtom(name: 'braces', directoryName: 'face'),
    NnipaAtom(name: 'beauty_mark', directoryName: 'face'),
    NnipaAtom(name: 'face_marks', directoryName: 'face'),
    NnipaAtom(name: 'delighted', directoryName: 'face'),
    NnipaAtom(name: 'skeptical', directoryName: 'face'),
  ];
}
