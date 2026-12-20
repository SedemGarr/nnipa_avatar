import 'dart:async';
import 'dart:math';

import 'package:material_ui/material_ui.dart';
import 'package:flutter/services.dart';
import 'package:nnipa_avatar/src/atoms/accessories.dart';
import 'package:nnipa_avatar/src/atoms/body.dart';
import 'package:nnipa_avatar/src/atoms/face.dart';
import 'package:nnipa_avatar/src/atoms/facial_hair.dart';
import 'package:nnipa_avatar/src/atoms/head.dart';
import 'package:nnipa_avatar/src/avatar_look.dart';
import 'package:nnipa_avatar/src/avatar_style.dart';
import 'package:nnipa_avatar/src/models/nnipa_atom.dart';
import 'package:nnipa_avatar/src/studio/avatar_parts.dart';
import 'package:nnipa_avatar/src/studio/studio_strings.dart';
import 'package:nnipa_avatar/src/studio/studio_style.dart';
import 'package:nnipa_avatar/src/theme.dart';
import 'package:nnipa_avatar/src/unlocks.dart';
import 'package:nnipa_avatar/src/widgets/nnipa_image.dart';

part 'nnipa_studio_tiles.dart';

/// Opens [studio] in a dialog on wide screens, or an almost-full-height
/// bottom sheet on phones.
Future<void> showNnipaStudio({
  required BuildContext context,
  required NnipaStudio studio,
}) {
  Widget header(BuildContext context, EdgeInsets padding) => Padding(
    padding: padding,
    child: Row(
      children: [
        Expanded(
          child: Text(
            studio.strings.title,
            style: Theme.of(context).textTheme.titleLarge,
            overflow: TextOverflow.ellipsis,
          ),
        ),
        IconButton(
          icon: studio.style.icon(context, NnipaStudioIcon.close),
          onPressed: () => Navigator.of(context).pop(),
        ),
      ],
    ),
  );

  if (MediaQuery.sizeOf(context).width >= NnipaStudio.wideBreakpoint) {
    return showDialog(
      context: context,
      builder: (context) => Dialog(
        insetPadding: const EdgeInsets.all(16),
        child: ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 780, maxHeight: 760),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              header(context, const EdgeInsets.fromLTRB(20, 16, 8, 0)),
              studio.style.divider(context, Axis.horizontal),
              Flexible(child: studio),
            ],
          ),
        ),
      ),
    );
  }
  // Phones get almost the whole screen: a dialog left the options grid only
  // a sliver of height.
  return showModalBottomSheet(
    context: context,
    isScrollControlled: true,
    useSafeArea: true,
    builder: (context) => FractionallySizedBox(
      heightFactor: 0.96,
      child: Column(
        children: [
          header(context, const EdgeInsets.fromLTRB(20, 0, 8, 4)),
          Expanded(child: studio),
        ],
      ),
    ),
  );
}

/// One summary per studio visit, for analytics.
class NnipaStudioStats {
  final bool changed;
  final int edits;
  final int shuffles;
  final int savedLooks;
  final AvatarLook look;

  const NnipaStudioStats({
    required this.changed,
    required this.edits,
    required this.shuffles,
    required this.savedLooks,
    required this.look,
  });
}

/// The avatar editor: a live preview, part categories and an option grid,
/// with shuffle, undo and saved looks.
class NnipaStudio extends StatefulWidget {
  /// The look the studio opens with: an [AvatarLook.code], or anything
  /// [AvatarLook.from] reads.
  final Object? initial;

  /// Called with the look's [AvatarLook.code] when the studio closes, just after it has
  /// gone, so it's safe to call setState or update state from here.
  final ValueChanged<String> onClose;

  /// Requirements the player has met (see [AvatarUnlocks]).
  final Set<int> earned;

  /// What the shuffle button leans towards. Every part can still be chosen.
  final AvatarStyle shuffleStyle;

  /// Called when a locked option is tapped, with the requirement it needs,
  /// e.g. for analytics. The studio shows the hint itself (see
  /// [lockedMessage]), above its own sheet or dialog.
  final void Function(AvatarPart part, int requirement)? onLockedTap;

  /// The hint shown when a locked option is tapped, e.g. "Earn the Robot
  /// badge to unlock this". Defaults to [NnipaStudioStrings.locked].
  final String Function(AvatarPart part, int requirement)? lockedMessage;

  /// Saved looks, newest first. Saving is hidden without
  /// [onSavedLooksChanged].
  final List<String> savedLooks;
  final ValueChanged<List<String>>? onSavedLooksChanged;

  /// Called once, as the studio closes, just before [onClose].
  final ValueChanged<NnipaStudioStats>? onStats;

  final NnipaStudioStrings strings;
  final NnipaStudioStyle style;

  const NnipaStudio({
    super.key,
    required this.initial,
    required this.onClose,
    this.earned = const {},
    this.shuffleStyle = AvatarStyle.any,
    this.onLockedTap,
    this.lockedMessage,
    this.savedLooks = const [],
    this.onSavedLooksChanged,
    this.onStats,
    this.strings = const NnipaStudioStrings(),
    this.style = const NnipaStudioStyle(),
  });

  /// From this width the studio shows preview and options side by side.
  static const double wideBreakpoint = 640;

  static const int maxSavedLooks = 6;

  @override
  State<NnipaStudio> createState() => _NnipaStudioState();
}

class _NnipaStudioState extends State<NnipaStudio> {
  late AvatarLook _look = AvatarLook.from(widget.initial);
  final List<AvatarLook> _history = [];
  final Set<AvatarPart> _keep = {};
  final Random _rng = Random();
  late List<String> _saved = widget.savedLooks;
  AvatarPart _part = AvatarPart.head;
  bool _fullBody = false;
  int _shuffles = 0;
  int _edits = 0;

  /// The locked-item hint on show, if any.
  String? _hint;
  Timer? _hintTimer;

  NnipaStudioStrings get _strings => widget.strings;
  NnipaStudioStyle get _style => widget.style;
  bool get _canSave => widget.onSavedLooksChanged != null;

  @override
  void dispose() {
    _hintTimer?.cancel();
    final code = _look.code;
    final stats = NnipaStudioStats(
      changed: _look != AvatarLook.from(widget.initial),
      edits: _edits,
      shuffles: _shuffles,
      savedLooks: _saved.length,
      look: _look,
    );
    final onStats = widget.onStats;
    final onClose = widget.onClose;
    // The tree is locked while the studio is disposed, so callers couldn't
    // rebuild or update state from these. They run as soon as it's done.
    scheduleMicrotask(() {
      onStats?.call(stats);
      onClose(code);
    });
    super.dispose();
  }

  void _set(AvatarLook look) {
    if (look == _look) return;
    _edits++;
    setState(() {
      _history.add(_look);
      if (_history.length > 40) _history.removeAt(0);
      _look = look;
    });
  }

  void _undo() {
    if (_history.isEmpty) return;
    setState(() => _look = _history.removeLast());
  }

  void _shuffle() {
    HapticFeedback.lightImpact();
    _shuffles++;
    _set(
      _look.shuffled(
        _rng,
        keep: _keep,
        earnedBadges: widget.earned,
        style: widget.shuffleStyle,
      ),
    );
  }

  void _saveLook() {
    final code = _look.code;
    setState(() {
      _saved = [
        code,
        ..._saved.where((c) => c != code),
      ].take(NnipaStudio.maxSavedLooks).toList();
    });
    widget.onSavedLooksChanged?.call(_saved);
  }

  void _removeSaved(String code) {
    setState(() => _saved = _saved.where((c) => c != code).toList());
    widget.onSavedLooksChanged?.call(_saved);
  }

  void _pick(AvatarPart part, int i) {
    final badge = AvatarUnlocks.badgeFor(part, i);
    if (badge != null && !widget.earned.contains(badge)) {
      widget.onLockedTap?.call(part, badge);
      _showHint(widget.lockedMessage?.call(part, badge) ?? _strings.locked);
      return;
    }
    HapticFeedback.selectionClick();
    // Picking an outfit or pose shows it on the preview: the bust wears the
    // outfit, the full body the pose. Inside setState, since _set doesn't
    // rebuild when the pick is the current one, which used to leave the
    // preview to flip on its own at the next rebuild.
    final mode = switch (part) {
      AvatarPart.pose => true,
      AvatarPart.outfit => false,
      _ => _fullBody,
    };
    if (mode != _fullBody) setState(() => _fullBody = mode);
    _set(_look.withPart(part, i));
  }

  /// Shown inside the studio rather than through the app's ScaffoldMessenger,
  /// whose snackbars sit under the studio's sheet or dialog.
  void _showHint(String message) {
    _hintTimer?.cancel();
    setState(() => _hint = message);
    _hintTimer = Timer(const Duration(seconds: 3), () {
      if (mounted) setState(() => _hint = null);
    });
  }

  Widget _withHint(Widget child) {
    final theme = Theme.of(context);
    final snack = theme.snackBarTheme;
    final hint = _hint;
    return Stack(
      children: [
        child,
        Positioned(
          left: 16,
          right: 16,
          bottom: 16 + MediaQuery.paddingOf(context).bottom,
          child: IgnorePointer(
            child: AnimatedSwitcher(
              duration: NnipaTheme.of(context).animationDuration,
              transitionBuilder: (child, animation) => FadeTransition(
                opacity: animation,
                child: SlideTransition(
                  position: Tween(
                    begin: const Offset(0, 0.3),
                    end: Offset.zero,
                  ).animate(animation),
                  child: child,
                ),
              ),
              child: hint == null
                  ? const SizedBox.shrink()
                  : Center(
                      key: ValueKey(hint),
                      child: ConstrainedBox(
                        constraints: const BoxConstraints(maxWidth: 560),
                        child: Material(
                          elevation: snack.elevation ?? 6,
                          color:
                              snack.backgroundColor ??
                              theme.colorScheme.inverseSurface,
                          shape:
                              snack.shape ??
                              RoundedRectangleBorder(
                                borderRadius: BorderRadius.circular(8),
                              ),
                          child: Padding(
                            padding: const EdgeInsets.symmetric(
                              horizontal: 16,
                              vertical: 14,
                            ),
                            child: Semantics(
                              liveRegion: true,
                              child: Text(
                                hint,
                                style:
                                    snack.contentTextStyle ??
                                    theme.textTheme.bodyMedium?.copyWith(
                                      color: theme.colorScheme.onInverseSurface,
                                    ),
                              ),
                            ),
                          ),
                        ),
                      ),
                    ),
            ),
          ),
        ),
      ],
    );
  }

  // ── Building ──────────────────────────────────────────────────────────────

  Widget _modeChips({required double spacing}) {
    return Wrap(
      spacing: spacing,
      runSpacing: spacing,
      children: [
        ChoiceChip(
          label: Text(_strings.sticker),
          selected: !_fullBody,
          onSelected: (_) => setState(() => _fullBody = false),
        ),
        ChoiceChip(
          label: Text(_strings.fullBody),
          selected: _fullBody,
          onSelected: (_) => setState(() => _fullBody = true),
        ),
      ],
    );
  }

  Widget _previewAvatar({required double sticker, required double card}) {
    final code = _look.code;
    return AnimatedSwitcher(
      duration: NnipaTheme.of(context).animationDuration,
      child: KeyedSubtree(
        key: ValueKey(_fullBody),
        child: _style.avatar(
          context,
          code,
          fullBody: _fullBody,
          size: _fullBody ? card : sticker,
          animate: true,
        ),
      ),
    );
  }

  List<Widget> _actions(EdgeInsets padding) => [
    _style.button(
      context,
      _shuffle,
      AnimatedRotation(
        turns: _shuffles.toDouble(),
        duration: const Duration(milliseconds: 500),
        curve: Curves.easeOutBack,
        child: _style.icon(context, NnipaStudioIcon.shuffle),
      ),
      Text(_strings.shuffle),
      padding,
    ),
    IconButton(
      tooltip: _strings.undo,
      onPressed: _history.isEmpty ? null : _undo,
      icon: _style.icon(context, NnipaStudioIcon.undo),
    ),
    if (_canSave)
      IconButton(
        tooltip: _strings.saveLook,
        onPressed: _saveLook,
        icon: _style.icon(context, NnipaStudioIcon.saveLook),
      ),
  ];

  Widget _savedThumb(String code, double size) => GestureDetector(
    onTap: () => _set(AvatarLook.parse(code)),
    onLongPress: () => _removeSaved(code),
    child: _style.avatar(context, code, fullBody: false, size: size),
  );

  Widget _preview() {
    return Column(
      mainAxisSize: MainAxisSize.min,
      children: [
        _modeChips(spacing: 8),
        const SizedBox(height: 16),
        SizedBox(
          height: 210,
          child: Center(child: _previewAvatar(sticker: 150, card: 150)),
        ),
        const SizedBox(height: 16),
        // Wraps the icon buttons under Shuffle in a narrow side column.
        Wrap(
          alignment: WrapAlignment.center,
          crossAxisAlignment: WrapCrossAlignment.center,
          spacing: 8,
          runSpacing: 4,
          children: _actions(
            const EdgeInsets.symmetric(horizontal: 16, vertical: 12),
          ),
        ),
        if (_saved.isNotEmpty) ...[
          const SizedBox(height: 12),
          Text(
            _strings.savedLooks,
            style: Theme.of(context).textTheme.labelLarge,
          ),
          const SizedBox(height: 6),
          Wrap(
            spacing: 8,
            runSpacing: 8,
            children: [for (final code in _saved) _savedThumb(code, 44)],
          ),
        ],
      ],
    );
  }

  Widget _categories() {
    return SizedBox(
      height: 48,
      child: ListView(
        scrollDirection: Axis.horizontal,
        padding: const EdgeInsets.symmetric(horizontal: 16),
        children: [
          for (final part in AvatarPart.values)
            Padding(
              padding: const EdgeInsets.only(right: 8),
              child: ChoiceChip(
                avatar: _keep.contains(part)
                    ? _style.icon(context, NnipaStudioIcon.locked, size: 14)
                    : null,
                label: Text(_strings.labelFor(part)),
                selected: _part == part,
                onSelected: (_) => setState(() => _part = part),
              ),
            ),
        ],
      ),
    );
  }

  Widget _keepChip() {
    final part = _part;
    final keep = _keep.contains(part);
    return FilterChip(
      avatar: _style.icon(
        context,
        keep ? NnipaStudioIcon.locked : NnipaStudioIcon.unlocked,
        size: 16,
      ),
      showCheckmark: false,
      label: Text(_strings.keep),
      selected: keep,
      onSelected: (v) =>
          setState(() => v ? _keep.add(part) : _keep.remove(part)),
    );
  }

  static const SliverGridDelegate _grid =
      SliverGridDelegateWithMaxCrossAxisExtent(
        maxCrossAxisExtent: 84,
        mainAxisSpacing: 10,
        crossAxisSpacing: 10,
      );

  Widget _tile(BuildContext context, int i) {
    final part = _part;
    final badge = AvatarUnlocks.badgeFor(part, i);
    final selected = _look.valueOf(part) == i;
    return _OptionTile(
      style: _style,
      selected: selected,
      locked: badge != null && !widget.earned.contains(badge),
      onTap: () => _pick(part, i),
      child: _thumbnail(part, i, selected: selected),
    );
  }

  Widget _options() {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Padding(
          padding: const EdgeInsets.fromLTRB(16, 8, 16, 0),
          child: _keepChip(),
        ),
        Flexible(
          child: GridView.builder(
            padding: const EdgeInsets.all(16),
            gridDelegate: _grid,
            itemCount: _part.optionCount,
            itemBuilder: _tile,
          ),
        ),
      ],
    );
  }

  /// Phone header: preview on the left, actions and saved looks beside it.
  Widget _compactPreview() {
    return Row(
      crossAxisAlignment: CrossAxisAlignment.center,
      children: [
        SizedBox(
          width: 120,
          height: 150,
          child: Center(child: _previewAvatar(sticker: 112, card: 104)),
        ),
        const SizedBox(width: 12),
        Expanded(
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            mainAxisSize: MainAxisSize.min,
            children: [
              _modeChips(spacing: 6),
              const SizedBox(height: 10),
              Wrap(
                crossAxisAlignment: WrapCrossAlignment.center,
                spacing: 4,
                runSpacing: 6,
                children: _actions(
                  const EdgeInsets.symmetric(horizontal: 14, vertical: 10),
                ),
              ),
              if (_saved.isNotEmpty) ...[
                const SizedBox(height: 8),
                SizedBox(
                  height: 44,
                  child: ListView(
                    scrollDirection: Axis.horizontal,
                    children: [
                      for (final c in _saved)
                        Padding(
                          padding: const EdgeInsets.only(right: 8),
                          child: _savedThumb(c, 40),
                        ),
                    ],
                  ),
                ),
              ],
            ],
          ),
        ),
      ],
    );
  }

  /// The look's pen colour, unless it would vanish into the tiles (black
  /// ink on a dark theme): then whichever ink reads on them. Only the
  /// thumbnails change; the preview keeps the look's own colours.
  Color _thumbnailInk(Color tile) {
    final ink = _look.inkColor;
    return NnipaTheme.contrast(ink, tile) >= 3 ? ink : NnipaTheme.inkOn(tile);
  }

  Widget _thumbnail(AvatarPart part, int i, {required bool selected}) {
    final theme = NnipaTheme.of(context);
    // The default tile's colours; a custom tileBuilder should keep to them.
    final tile = selected ? theme.highlight : theme.card;
    final pen = _thumbnailInk(tile);
    final label = Theme.of(context).textTheme.labelSmall
        ?.copyWith(color: NnipaTheme.inkOn(tile));
    final skin = NnipaColors(fill: _look.skinColor, ink: pen);
    final ink = NnipaColors(ink: pen);
    Widget atom(NnipaAtom a, NnipaColors c) => FittedBox(
      child: NnipaImage(atom: a, size: 48, colors: c),
    );
    // Features fill only the middle of the head canvas, so zoom in on it.
    // Accessories sit lower, to take in necklaces as well as glasses.
    Widget feature(NnipaAtom a, {double y = 0.27, double zoom = 0.5}) =>
        FittedBox(
          child: Align(
            alignment: Alignment(0, y),
            widthFactor: zoom,
            heightFactor: zoom,
            child: NnipaImage(atom: a, size: 96, colors: ink),
          ),
        );
    // Scaled to fit: icon plus two lines overflowed small tiles.
    Widget auto() => FittedBox(
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          IconTheme.merge(
            data: IconThemeData(color: label?.color),
            child: _style.icon(context, NnipaStudioIcon.auto, size: 22),
          ),
          Text(
            _strings.auto,
            textAlign: TextAlign.center,
            maxLines: 2,
            style: label,
          ),
        ],
      ),
    );
    final background = avatarBackground(context, _look, _look.seed);
    Widget swatch(Color c) => Container(
      decoration: ShapeDecoration(color: c, shape: _style.swatch(context)),
    );

    return switch (part) {
      AvatarPart.head => atom(Head.atoms[i], skin),
      AvatarPart.face => feature(Face.atoms[i]),
      AvatarPart.facialHair => feature(FacialHair.atoms[i]),
      AvatarPart.accessory => feature(
        Accessories.atoms[i],
        y: 0.81,
        zoom: 0.55,
      ),
      AvatarPart.outfit => i == 0 ? auto() : atom(Body.atoms[i - 1], skin),
      AvatarPart.pose =>
        i == 0 ? auto() : atom(_look.copyWith(pose: i).poseAtom, skin),
      AvatarPart.skin => swatch(AvatarLook.skinTones[i]),
      AvatarPart.ink => swatch(AvatarLook.inks[i]),
      AvatarPart.background => () {
        final colour = avatarBackground(
          context,
          _look.copyWith(background: i),
          _look.seed,
        );
        return Stack(
          alignment: Alignment.center,
          children: [
            swatch(colour),
            if (i == 0)
              Text(
                _strings.classic,
                style: label?.copyWith(color: NnipaTheme.inkOn(colour)),
              ),
          ],
        );
      }(),
      AvatarPart.pattern => ClipOval(
        child: CustomPaint(
          painter: AvatarPatternPainter(color: background, pattern: i),
          // A CustomPaint without a child takes no space, so the patterned
          // tiles need something to fill them or they draw nothing.
          child: i == 0
              ? Center(
                  child: Text(
                    _strings.plain,
                    style: label?.copyWith(color: NnipaTheme.inkOn(background)),
                  ),
                )
              : const SizedBox.expand(),
        ),
      ),
    };
  }

  @override
  Widget build(BuildContext context) {
    final wide = MediaQuery.sizeOf(context).width >= NnipaStudio.wideBreakpoint;
    final editor = Column(
      mainAxisSize: MainAxisSize.min,
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        const SizedBox(height: 12),
        _categories(),
        Flexible(child: _options()),
      ],
    );

    if (wide) {
      return _withHint(
        Row(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            SizedBox(
              width: 280,
              child: SingleChildScrollView(
                padding: const EdgeInsets.all(20),
                child: _preview(),
              ),
            ),
            _style.divider(context, Axis.vertical),
            Expanded(child: editor),
          ],
        ),
      );
    }

    return _withHint(
      CustomScrollView(
        slivers: [
          SliverToBoxAdapter(
            child: Padding(
              padding: const EdgeInsets.fromLTRB(16, 4, 16, 8),
              child: _compactPreview(),
            ),
          ),
          SliverPersistentHeader(
            pinned: true,
            delegate: _PinnedHeader(
              height: 112,
              child: ColoredBox(
                color: NnipaTheme.of(context).card,
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    _style.divider(context, Axis.horizontal),
                    const SizedBox(height: 8),
                    _categories(),
                    Padding(
                      padding: const EdgeInsets.fromLTRB(16, 4, 16, 0),
                      child: _keepChip(),
                    ),
                  ],
                ),
              ),
            ),
          ),
          SliverPadding(
            padding: const EdgeInsets.fromLTRB(16, 8, 16, 24),
            sliver: SliverGrid(
              gridDelegate: _grid,
              delegate: SliverChildBuilderDelegate(
                _tile,
                childCount: _part.optionCount,
              ),
            ),
          ),
        ],
      ),
    );
  }
}
