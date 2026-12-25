import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:todo_list/auth_gate.dart';

class Rigester extends StatefulWidget {
  const Rigester({super.key});

  @override
  State<Rigester> createState() => _RigesterState();
}

class _RigesterState extends State<Rigester> {
  bool isLogin = false;
  TextEditingController email = TextEditingController();
  TextEditingController password = TextEditingController();

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: isLogin
          ? SizedBox.expand(
              child: Consumer(
                builder: (context, ref, child) => Column(
                  spacing: 20,

                  mainAxisAlignment: MainAxisAlignment.center,
                  crossAxisAlignment: CrossAxisAlignment.center,
                  children: [
                    Text('login'),
                    TextField(
                      controller: email,
                      decoration: InputDecoration(
                        constraints: BoxConstraints(maxWidth: 300),
                      ),
                    ),
                    TextField(
                      controller: password,
                      decoration: InputDecoration(
                        constraints: BoxConstraints(maxWidth: 300),
                      ),
                    ),

                    ElevatedButton(
                      onPressed: () {
                        ref.read(auth).login(email.text, password.text);
                      },
                      child: Text('login'),
                    ),
                    ElevatedButton(
                      onPressed: () {
                        isLogin = false;
                        setState(() {});
                      },
                      child: Text('rigester'),
                    ),
                  ],
                ),
              ),
            )
          : SizedBox.expand(
              child: Consumer(
                builder: (context, ref, child) => Column(
                  crossAxisAlignment: CrossAxisAlignment.center,
                  spacing: 20,
                  mainAxisAlignment: MainAxisAlignment.center,

                  children: [
                    Text('rigester'),
                    TextField(
                      controller: email,
                      decoration: InputDecoration(
                        constraints: BoxConstraints(maxWidth: 300),
                      ),
                    ),
                    TextField(
                      controller: password,
                      decoration: InputDecoration(
                        constraints: BoxConstraints(maxWidth: 300),
                      ),
                    ),
                    ElevatedButton(
                      onPressed: () {
                        ref.read(auth).rigester(email.text, password.text);
                      },
                      child: Text('rigester'),
                    ),

                    ElevatedButton(
                      onPressed: () {
                        isLogin = true;
                        setState(() {});
                      },
                      child: Text(' to login'),
                    ),
                  ],
                ),
              ),
            ),
    );
  }
}
