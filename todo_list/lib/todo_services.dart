import 'dart:convert';

import 'package:dio/dio.dart';
import 'package:todo_list/app_client.dart';
import 'package:todo_list/todo_controller.dart';

class TodoServices {
  Dio dio = AppClient.dio;
  Future<Todo> getTodoById(int id) async {
    final Response response = await dio.get('/api/todos/totdo/$id');

    if (response.statusCode == 200) {
      final map = jsonDecode(response.data) as Map<String, dynamic>;
      return Todo.fromMap(map);
    } else {
      throw Exception();
    }
  }

  Future<List<Todo>> getTodoByUserId() async {
    final Response response = await dio.get('/api/todos/todos_user');
    if (response.statusCode == 200) {
      print(response.data);
      print('statesscodeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee');
      final list = List<Map<String, dynamic>>.from(response.data);
      return list.map((e) => Todo.fromMap(e)).toList();
      ;
    } else {
      throw Exception();
    }
  }

  Future<Todo> addTodo(Map<String, dynamic> data) async {
    final Response response = await dio.post(
      '/api/todos/todocreate',
      data: data,
    );
    if (response.statusCode == 200) {
      print('object');
      return Todo.fromMap(response.data);
    } else {
      throw Exception();
    }
  }

  Future<bool> updateTodo(int id, Map<String, dynamic> data) async {
    final Response response = await dio.put('/api/todos/totdo/$id', data: data);
    if (response.statusCode == 200) {
      return true;
    } else {
      throw Exception();
    }
  }

  Future<bool> deleteTodo(int id) async {
    final Response response = await dio.delete('/api/todos/todo/$id');
    if (response.statusCode == 200) {
      return true;
    } else {
      throw Exception();
    }
  }
}
