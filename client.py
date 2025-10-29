import socket
import threading 
import sys

HOST = '127.0.0.1'
PORT = 65432

def recv_msg(s):
    while True:
        try:
            data = s.recv(1024)
            if not data:
                print(f"Closing conn")
                sys.exit()
                
            msg = data.decode('utf-8')
            print(f"Server: {msg}")
            
        except Exception as e:
            
            print(f"{e} has occured")
            break
        
with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
    try:
        s.connect((HOST,PORT))
        
        recv_thread = threading.Thread(target = recv_msg, args = (s,))
        recv_thread.daemon = True
        recv_thread.start()
        
        while True:
            msg = input("You: ")
            s.sendall(msg.encode('utf-8'))
            
            if msg.strip().upper() == 'OK':
                print("Sent ok, quitting")
                break
            
    except Exception as e:
        print("f{e} has occured")
