// New items go at the END: saved avatars store an item's position, so
// reordering or removing one changes every avatar that uses it.

import 'package:nnipa_avatar/src/models/nnipa_atom.dart';

class FacialHair {
  const FacialHair._();

  static const List<NnipaAtom> atoms = [
    NnipaAtom(name: 'none', directoryName: 'facial-hair'),
    NnipaAtom(name: 'beard', directoryName: 'facial-hair'),
    NnipaAtom(name: 'moustache', directoryName: 'facial-hair'),
    NnipaAtom(name: 'goatee', directoryName: 'facial-hair'),
    NnipaAtom(name: 'stubble', directoryName: 'facial-hair'),
    NnipaAtom(name: 'grey_beard', directoryName: 'facial-hair'),
    NnipaAtom(name: 'chin_strap', directoryName: 'facial-hair'),
    NnipaAtom(name: 'long_beard', directoryName: 'facial-hair'),
    NnipaAtom(name: 'soul_patch', directoryName: 'facial-hair'),
    NnipaAtom(name: 'sideburns', directoryName: 'facial-hair'),
    NnipaAtom(name: 'grey_moustache', directoryName: 'facial-hair'),
    NnipaAtom(name: 'handlebar', directoryName: 'facial-hair'),
    NnipaAtom(name: 'boxed_beard', directoryName: 'facial-hair'),
    NnipaAtom(name: 'mutton_chops', directoryName: 'facial-hair'),
    NnipaAtom(name: 'pencil_moustache', directoryName: 'facial-hair'),
    NnipaAtom(name: 'braided_beard', directoryName: 'facial-hair'),
    NnipaAtom(name: 'patchy_beard', directoryName: 'facial-hair'),
    NnipaAtom(name: 'grey_goatee', directoryName: 'facial-hair'),
    NnipaAtom(name: 'imperial', directoryName: 'facial-hair'),
    NnipaAtom(name: 'horseshoe', directoryName: 'facial-hair'),
    NnipaAtom(name: 'grey_stubble', directoryName: 'facial-hair'),
    NnipaAtom(name: 'sunnah_beard', directoryName: 'facial-hair'),
  ];
}
