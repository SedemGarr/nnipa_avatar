import 'dart:math';

import 'package:material_ui/material_ui.dart';
import 'package:nnipa_avatar/nnipa_avatar.dart';

void main() => runApp(const ExampleApp());

class ExampleApp extends StatelessWidget {
  const ExampleApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Nnipa Avatar',
      theme: ThemeData(colorSchemeSeed: Colors.teal),
      home: const HomePage(),
    );
  }
}

class HomePage extends StatefulWidget {
  const HomePage({super.key});

  @override
  State<HomePage> createState() => _HomePageState();
}

class _HomePageState extends State<HomePage> {
  String _avatar = const AvatarLook(
    head: 0,
    face: 0,
    facialHair: 0,
    accessory: 0,
  ).shuffled(Random()).code;
  List<String> _saved = [];

  void _openStudio() {
    showNnipaStudio(
      context: context,
      studio: NnipaStudio(
        initial: _avatar,
        onClose: (code) => setState(() => _avatar = code),
        savedLooks: _saved,
        onSavedLooksChanged: (looks) => _saved = looks,
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Nnipa Avatar')),
      body: Center(
        child: Wrap(
          spacing: 24,
          runSpacing: 24,
          alignment: WrapAlignment.center,
          crossAxisAlignment: WrapCrossAlignment.center,
          children: [
            NnipaSticker(avatar: _avatar, size: 96, animate: true),
            NnipaSticker(avatar: _avatar, size: 64, prop: AvatarProp.crown),
            NnipaCard(avatar: _avatar, width: 160),
          ],
        ),
      ),
      floatingActionButton: FloatingActionButton.extended(
        onPressed: _openStudio,
        icon: const Icon(Icons.edit),
        label: const Text('Customise'),
      ),
    );
  }
}
