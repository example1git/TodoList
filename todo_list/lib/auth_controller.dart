import 'package:flutter/material.dart';
import 'package:todo_list/auth_services.dart';

class AuthController extends ChangeNotifier {
  bool authuntcated = false;
  AuthServices authServices = AuthServices();
  Future<void> rigester(String email, String password) async {
    try {
      final ok = await authServices.rigester(email, password);
      authuntcated = ok;
      print(ok);
      notifyListeners();
    } catch (e) {
      print(e);
    }
  }

  Future<void> login(String email, String password) async {
    try {
      final ok = await authServices.loggin(email, password);
      authuntcated = ok;
      print('sssssssssssssssssssssssssssssssssssssss');
      notifyListeners();
    } catch (e) {
      print(e);
    }
  }

  Future<void> logout() async {
    try {
      await authServices.logout();

      authuntcated = false;
      notifyListeners();
    } catch (e) {
      print(e);
    }
  }
}
