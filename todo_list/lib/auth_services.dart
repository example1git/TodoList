import 'package:dio/dio.dart';
import 'package:flutter_secure_storage/flutter_secure_storage.dart';
import 'package:todo_list/app_client.dart';

class AuthServices {
  Dio dio = AppClient.dio;
  final FlutterSecureStorage storage = FlutterSecureStorage();

  Future<bool> rigester(String email, String password) async {
    try {
      final response = await dio.post(
        '/api/auth/register',
        data: {'email': email, 'password': password},
      );
      final token = response.data['access_token'];
      await storage.write(key: 'access_key', value: token);
      return true;
    } catch (e) {
      return false;
    }
  }

  Future<bool> loggin(String email, String password) async {
    try {
      final response = await dio.post(
        '/api/auth/token',
        data: {'email': email, 'password': password},
      );
      final token = response.data['access_token'];
      await storage.write(key: 'access_key', value: token);
      return true;
    } catch (e) {
      print(e);
      return false;
    }
  }

  Future<void> logout() async {
    await storage.delete(key: 'access_key');
  }

  Future<bool> checkLogin() async {
    final token = await storage.read(key: 'access_key');
    if (token == null) {
      return false;
    } else {
      return true;
    }
  }
}
