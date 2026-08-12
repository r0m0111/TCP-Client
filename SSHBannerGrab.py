#!/usr/bin/python3

import socket 

s = socket.socket()

s.connect(("192.168.1.243",22)) ##input target ip


answer = s.recv(1024) ##read 1024 bytes and store

print(answer)

s.close()
