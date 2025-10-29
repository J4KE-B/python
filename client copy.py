import socket

HOST = '127.0.0.1'
PORT = 65432

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    try:
        s.connect((HOST,PORT))
        print(f"Connected on {HOST}:{PORT}")
        
        while True:
            
            msg = input("You: ")
            
            s.sendall(msg.encode('utf-8'))
            
            if msg.strip().upper() == 'OK':
                print("Sent OK,Quitting")
                break
            
            data = s.recv(1024)
            if not data:
                print("Server closed")
                break
            
            print(f"Server:{data.decode('utf-8')}")
            
    except Exception as e:
        print(f"An error occured: {e}")
    