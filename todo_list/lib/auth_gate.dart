import 'package:flutter/material.dart';
import 'package:flutter_secure_storage/flutter_secure_storage.dart';
import 'package:todo_list/auth_controller.dart';
import 'package:todo_list/auth_services.dart';
import 'package:todo_list/home.dart';
import 'package:todo_list/rigester.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

class AuthGate extends StatefulWidget {
  const AuthGate({super.key});

  @override
  State<AuthGate> createState() => _AuthGateState();
}

class _AuthGateState extends State<AuthGate> {
  bool islogin = false;
  void check() async {
    islogin = await AuthServices().checkLogin();
    setState(() {});
  }

  @override
  void initState() {
    super.initState();
    check();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      // floatingActionButton: FloatingActionButton(
      //   onPressed: () async {
      //     // print(await FlutterSecureStorage().read(key: 'access_key'));
      //   },
      // ),
      body: Center(
        child: ElevatedButton(
          onPressed: () {
            islogin
                ? Navigator.of(context).pushReplacement(
                    MaterialPageRoute(builder: (context) => Home()),
                  )
                : Navigator.of(context).pushReplacement(
                    MaterialPageRoute(builder: (context) => Rigester()),
                  );
          },
          child: Text('data'),
        ),
      ),
    );
  }
}

final auth = Provider((ref) => AuthController());
