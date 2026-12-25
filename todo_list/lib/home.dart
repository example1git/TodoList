import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:todo_list/todo_controller.dart';

class Home extends ConsumerStatefulWidget {
  const Home({super.key});

  @override
  ConsumerState<Home> createState() => _HomeState();
}

class _HomeState extends ConsumerState<Home> {
  @override
  void initState() {
    print('gettttttttttttttttttt');
    ref.read(todoProvider).getTodoes();
    // TODO: implement initState
    super.initState();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text('home')),
      floatingActionButton: FloatingActionButton(
        onPressed: () {
          print(ref.read(todoProvider).todoes.length);
          ref.read(todoProvider).addTodo(Todo(title: 'title3', desc: 'desc3'));
        },
      ),
      body: ListView.builder(
        itemCount: ref.read(todoProvider).todoes.length,
        itemBuilder: (BuildContext context, int index) {
          final todo = ref.read(todoProvider).todoes[index];
          return ListTile(
            title: Text(todo.title),
            subtitle: Text(todo.desc),
            trailing: SizedBox(
              width: 100,
              child: Row(
                children: [
                  Expanded(
                    child: IconButton(
                      onPressed: () {
                        ref.read(todoProvider).deleteTodo(todo.id!);
                      },
                      icon: Icon(Icons.delete),
                    ),
                  ),
                  Expanded(
                    child: Icon(todo.isCompleted ? Icons.check : Icons.close),
                  ),
                ],
              ),
            ),
            leading: IconButton(
              onPressed: () {
                // ref.read(todoProvider).updateTodo(todo);
              },
              icon: Icon(Icons.edit),
            ),
          );
        },
      ),
    );
  }
}
