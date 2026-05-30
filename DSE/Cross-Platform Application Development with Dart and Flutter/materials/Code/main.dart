import 'package:flutter/material.dart';

void main() => runApp(const MaterialApp(home: StarterApp()));

class StarterApp extends StatelessWidget {
  const StarterApp({super.key});

  @override
  Widget build(BuildContext context) {
    final tasks = ['Setup', 'Layout', 'Navigation', 'Project'];
    return Scaffold(
      appBar: AppBar(title: const Text('Cross-Platform Application Development with Dart and Flutter')),
      body: ListView(
        children: tasks.map((task) => ListTile(title: Text(task))).toList(),
      ),
    );
  }
}

