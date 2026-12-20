import 'package:material_ui/material_ui.dart';
import 'package:flutter_svg/flutter_svg.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:nnipa_avatar/nnipa_avatar.dart';

/// Head 2, ink 2, outfit 2, and 1 for everything else.
const String _code = 'n1AgEBAQECAgEBAQ';

Widget _app(Widget child, {Size size = const Size(400, 800)}) => MediaQuery(
  data: MediaQueryData(size: size),
  child: MaterialApp(
    home: Scaffold(body: Center(child: child)),
  ),
);

Future<void> _loadSvgs(WidgetTester tester) async {
  // Asset loading is real async work; let it finish outside the fake clock.
  await tester.runAsync(
    () => Future<void>.delayed(const Duration(milliseconds: 300)),
  );
  await tester.pump();
}

void main() {
  testWidgets('sticker and card load their SVGs from the package', (
    tester,
  ) async {
    await tester.pumpWidget(
      _app(
        const Column(
          children: [
            NnipaSticker(avatar: _code, prop: AvatarProp.crown),
            NnipaCard(avatar: _code, width: 120),
          ],
        ),
      ),
    );
    await _loadSvgs(tester);
    expect(tester.takeException(), isNull);
    expect(find.byType(SvgPicture), findsWidgets);

    // Every part resolves to a bundled asset.
    final bundle = DefaultAssetBundle.of(
      tester.element(find.byType(NnipaSticker)),
    );
    final look = AvatarLook.parse(_code);
    for (final atom in [
      look.nnipa.head,
      look.nnipa.face,
      look.outfitAtom,
      look.poseAtom,
    ]) {
      final key =
          'packages/$nnipaPackage/assets/nnipa/${atom.directoryName}/${atom.name}.svg';
      final data = await tester.runAsync(() => bundle.load(key));
      expect(data!.lengthInBytes, greaterThan(0), reason: key);
    }
  });

  testWidgets('NnipaTheme falls back to the colour scheme', (tester) async {
    late NnipaTheme theme;
    await tester.pumpWidget(
      _app(
        Builder(
          builder: (context) {
            theme = NnipaTheme.of(context);
            return const SizedBox();
          },
        ),
      ),
    );
    expect(theme.backgrounds, hasLength(AvatarLook.backgrounds - 1));
  });

  for (final size in [const Size(400, 800), const Size(1000, 800)]) {
    testWidgets('studio edits, shuffles and reports on close (${size.width})', (
      tester,
    ) async {
      tester.view.physicalSize = size;
      tester.view.devicePixelRatio = 1;
      addTearDown(tester.view.reset);

      String? closedWith;
      NnipaStudioStats? stats;
      List<String>? saved;
      await tester.pumpWidget(
        MaterialApp(
          home: Scaffold(
            body: Builder(
              builder: (context) => TextButton(
                onPressed: () => showNnipaStudio(
                  context: context,
                  studio: NnipaStudio(
                    initial: _code,
                    onClose: (c) => closedWith = c,
                    onStats: (s) => stats = s,
                    onSavedLooksChanged: (s) => saved = s,
                  ),
                ),
                child: const Text('open'),
              ),
            ),
          ),
        ),
      );
      await tester.tap(find.text('open'));
      await tester.pumpAndSettle();

      await tester.tap(find.text('Shuffle me'));
      await tester.pump(const Duration(seconds: 1));
      await tester.tap(find.byTooltip('Save look'));
      await tester.pump();
      expect(saved, hasLength(1));

      await tester.tap(find.byIcon(Icons.close));
      await tester.pumpAndSettle();
      expect(closedWith, isNotNull);
      expect(stats!.shuffles, 1);
      expect(closedWith, stats!.look.code);
    });
  }

  testWidgets('onClose can rebuild the screen that opened the studio', (
    tester,
  ) async {
    String? avatar;
    await tester.pumpWidget(
      MaterialApp(
        home: Scaffold(
          body: StatefulBuilder(
            builder: (context, setState) => TextButton(
              onPressed: () => showNnipaStudio(
                context: context,
                studio: NnipaStudio(
                  initial: _code,
                  // Used to throw: the studio called this while being disposed.
                  onClose: (code) => setState(() => avatar = code),
                ),
              ),
              child: Text(avatar == null ? 'open' : 'closed'),
            ),
          ),
        ),
      ),
    );
    await tester.tap(find.text('open'));
    await tester.pumpAndSettle();
    await tester.tap(find.byIcon(Icons.close));
    await tester.pumpAndSettle();

    expect(tester.takeException(), isNull);
    expect(find.text('closed'), findsOneWidget);
    expect(avatar, _code);
  });

  testWidgets('every pattern tile in the studio is drawn', (tester) async {
    await tester.pumpWidget(
      MaterialApp(
        home: Scaffold(
          body: Builder(
            builder: (context) => TextButton(
              onPressed: () => showNnipaStudio(
                context: context,
                studio: NnipaStudio(initial: _code, onClose: (_) {}),
              ),
              child: const Text('open'),
            ),
          ),
        ),
      ),
    );
    await tester.tap(find.text('open'));
    await tester.pumpAndSettle();
    // Pattern is the last tab, so scroll the row of tabs to it.
    await tester.dragUntilVisible(
      find.text('Pattern'),
      find.byWidgetPredicate(
        (widget) =>
            widget is ListView && widget.scrollDirection == Axis.horizontal,
      ),
      const Offset(-200, 0),
    );
    await tester.pumpAndSettle();
    await tester.tap(find.text('Pattern'));
    await tester.pumpAndSettle();

    final tiles = find.byWidgetPredicate(
      (widget) =>
          widget is CustomPaint && widget.painter is AvatarPatternPainter,
    );
    // One per pattern, plus the preview's own background.
    expect(tiles.evaluate().length, greaterThanOrEqualTo(AvatarLook.patterns));
    for (final tile in tiles.evaluate()) {
      expect(
        tile.size!.width,
        greaterThan(0),
        reason: 'pattern tiles must not collapse',
      );
    }
  });

  testWidgets('stickers can make room for their prop', (tester) async {
    await tester.pumpWidget(
      _app(
        const Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            NnipaSticker(avatar: _code, size: 100, prop: AvatarProp.crown),
            NnipaSticker(
              avatar: _code,
              size: 100,
              prop: AvatarProp.crown,
              reservePropSpace: true,
            ),
            NnipaSticker(
              avatar: _code,
              size: 100,
              prop: AvatarProp.sparkle,
              reservePropSpace: true,
            ),
          ],
        ),
      ),
    );
    await _loadSvgs(tester);

    final frames = find.byType(NnipaPropFrame);
    expect(tester.getSize(frames.at(0)), const Size(100, 100));
    expect(tester.getSize(frames.at(1)), const Size(100, 142));
    expect(tester.getSize(frames.at(2)), const Size(112, 112));
  });

  testWidgets('avatars are silent to screen readers unless labelled', (
    tester,
  ) async {
    final handle = tester.ensureSemantics();
    await tester.pumpWidget(
      _app(
        const Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            NnipaSticker(
              avatar: _code,
              semanticLabel: "CleverOtter482's avatar",
            ),
            NnipaCard(avatar: _code, width: 120),
          ],
        ),
      ),
    );
    await _loadSvgs(tester);

    expect(find.bySemanticsLabel("CleverOtter482's avatar"), findsOneWidget);
    expect(tester.getSemantics(find.byType(NnipaCard)).label, isEmpty);
    handle.dispose();
  });

  testWidgets('a cutout outlines its child without changing its size', (
    tester,
  ) async {
    await tester.pumpWidget(
      _app(
        NnipaCutout(
          color: Colors.white,
          child: SizedBox(
            height: 200,
            child: FittedBox(
              child: NnipaFigure(look: AvatarLook.parse(_code), fullBody: true),
            ),
          ),
        ),
      ),
    );
    await _loadSvgs(tester);

    expect(tester.takeException(), isNull);
    expect(tester.getSize(find.byType(NnipaCutout)).height, 200);
  });

  testWidgets('a capture turns an avatar into PNG bytes', (tester) async {
    final controller = NnipaCaptureController();
    await tester.pumpWidget(
      _app(
        NnipaCapture(
          controller: controller,
          child: const NnipaSticker(avatar: _code, size: 80),
        ),
      ),
    );
    await _loadSvgs(tester);

    final png = await tester.runAsync(() => controller.toPng(pixelRatio: 2));
    // The PNG signature.
    expect(png!.sublist(0, 4), [0x89, 0x50, 0x4E, 0x47]);
    expect(() => NnipaCaptureController().toImage(), throwsStateError);
  });

  group('studio', () {
    const strings = NnipaStudioStrings();

    Future<void> open(
      WidgetTester tester,
      NnipaStudio studio, {
      ThemeData? theme,
    }) async {
      await tester.pumpWidget(
        MaterialApp(
          theme: theme,
          home: Scaffold(
            body: Builder(
              builder: (context) => TextButton(
                onPressed: () =>
                    showNnipaStudio(context: context, studio: studio),
                child: const Text('open'),
              ),
            ),
          ),
        ),
      );
      await tester.tap(find.text('open'));
      await tester.pumpAndSettle();
    }

    Future<void> showTab(WidgetTester tester, String label) async {
      await tester.dragUntilVisible(
        find.text(label),
        find.byWidgetPredicate(
          (w) => w is ListView && w.scrollDirection == Axis.horizontal,
        ),
        const Offset(-200, 0),
      );
      await tester.pump();
      await tester.pump(const Duration(seconds: 1));
      await tester.tap(find.text(label));
      await tester.pump();
      await tester.pump(const Duration(seconds: 1));
    }

    Finder tiles() => find.descendant(
      of: find.byType(SliverGrid),
      matching: find.byWidgetPredicate(
        (w) => w is Semantics && w.properties.button == true,
      ),
    );

    ChoiceChip chip(WidgetTester tester, String label) => tester.widget(
      find.ancestor(of: find.text(label), matching: find.byType(ChoiceChip)),
    );

    tearDown(() => AvatarUnlocks.configure(AvatarUnlockRules.none));

    testWidgets('a locked item shows its hint inside the studio', (
      tester,
    ) async {
      AvatarUnlocks.configure(const AvatarUnlockRules(inks: {1: 99}));
      final tapped = <int>[];
      await open(
        tester,
        NnipaStudio(
          initial: _code,
          onClose: (_) {},
          onLockedTap: (part, badge) => tapped.add(badge),
          lockedMessage: (part, badge) => 'Earn badge $badge',
        ),
      );
      await showTab(tester, strings.ink);
      await tester.tap(tiles().at(1));
      await tester.pumpAndSettle();

      expect(tapped, [99]);
      // Part of the studio's own route, so drawn above its sheet.
      expect(
        find.descendant(
          of: find.byType(NnipaStudio),
          matching: find.text('Earn badge 99'),
        ),
        findsOneWidget,
      );
      await tester.pump(const Duration(seconds: 3));
      await tester.pumpAndSettle();
      expect(find.text('Earn badge 99'), findsNothing);
    });

    testWidgets('re-picking the current outfit shows the sticker at once', (
      tester,
    ) async {
      await open(tester, NnipaStudio(initial: _code, onClose: (_) {}));
      await tester.tap(find.text(strings.fullBody));
      // It breathes, so it never settles.
      await tester.pump(const Duration(seconds: 1));
      expect(chip(tester, strings.fullBody).selected, isTrue);

      await showTab(tester, strings.outfit);
      final current = AvatarLook.parse(_code).outfit;
      await tester.tap(tiles().at(current));
      await tester.pump();
      await tester.pump(const Duration(seconds: 1));

      // The chips and the preview agree straight away, rather than the
      // preview switching later on an unrelated rebuild.
      expect(chip(tester, strings.sticker).selected, isTrue);
      expect(chip(tester, strings.fullBody).selected, isFalse);
      expect(find.byType(NnipaCard), findsNothing);
    });

    testWidgets('dark-theme thumbnails use an ink that reads on the tiles', (
      tester,
    ) async {
      final dark = ThemeData(brightness: Brightness.dark);
      await open(
        tester,
        // Black ink (option 0) on a dark card.
        NnipaStudio(
          initial: AvatarLook.parse(_code).copyWith(ink: 0).code,
          onClose: (_) {},
        ),
        theme: dark,
      );
      await showTab(tester, strings.face);
      final card = NnipaTheme.fromColorScheme(dark.colorScheme).card;
      final images = find.descendant(
        of: find.byType(SliverGrid),
        matching: find.byType(NnipaImage),
      );
      expect(images, findsWidgets);
      for (final image in images.evaluate()) {
        final ink = (image.widget as NnipaImage).colors!.ink!;
        expect(NnipaTheme.contrast(ink, card), greaterThanOrEqualTo(3));
      }
    });
  });

  test('contrast is the WCAG ratio', () {
    const black = Color(0xFF000000), white = Color(0xFFFFFFFF);
    expect(NnipaTheme.contrast(black, white), closeTo(21, 0.01));
    expect(NnipaTheme.contrast(white, black), closeTo(21, 0.01));
    expect(NnipaTheme.contrast(black, black), 1);
  });
}
