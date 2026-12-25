import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:todo_list/todo_services.dart';

class TodoController extends ChangeNotifier {
  List<Todo> _todoes = [];
  List<Todo> get todoes => _todoes;

  TodoServices todoServices = TodoServices();

  Future<void> getTodoes() async {
    try {
      _todoes = await todoServices.getTodoByUserId();

      print('gggggggggggggggggggggggggggggggggggggggg');
    } catch (e) {
      print('eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee fetch');
      print(e);
    }
  }

  Future<void> addTodo(Todo todo) async {
    try {
      await todoServices.addTodo(todo.toMap());
    } catch (e) {
      print('eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee add');
      print(e);
    }
  }

  Future<void> updateTodo(Todo todo) async {
    try {
      await todoServices.updateTodo(todo.id!, todo.toMap());
    } catch (e) {
      print('eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee update');
      print(e);
    }
  }

  Future<void> deleteTodo(int id) async {
    try {
      final isDelete = await todoServices.deleteTodo(id);
      if (!isDelete) {
        return;
      }
      _todoes.removeWhere((element) => element.id == id);
    } catch (e) {
      print('eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee delete');
      print(e);
    }
  }
}

class Todo {
  final int? id;
  final String title;
  final String desc;
  final bool isCompleted;

  Todo({
    this.id,
    required this.title,
    required this.desc,
    this.isCompleted = false,
  });
  Map<String, dynamic> toMap() {
    return {'title': title, "desc": desc, 'is_completed': isCompleted};
  }

  factory Todo.fromMap(Map<String, dynamic> map) {
    return Todo(
      id: map['id'],
      title: map['title'],
      desc: map['desc'],
      isCompleted: map['is_completed'],
    );
  }
}

final todoProvider = Provider((ref) => TodoController());
