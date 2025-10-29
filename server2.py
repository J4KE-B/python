import socket

HOST = '127.0.0.1'
PORT = 65432

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
     
     s.bind((HOST,PORT))
     s.listen(1)
     print(f"Server listening on {HOST}:{PORT}")
     
     while True:
         conn, addr = s.accept()
         print(f"Connected by {addr}")
         
         with conn:
             
             while True:
                 data = conn.recv(1024)
                 if not data:
                     print(f"Connection closed")
                     break
                 
                 msg = data.decode('utf-8')
                 print(f"Client{addr} says: {msg}")
                 
                 if msg.strip().upper() == 'OK':
                     print(f"Client{addr} sent OK, Closing")
                     break
                 
                 response = f"Server received:{msg}"
                 conn.sendall(response.encode('utf-8'))
                 
                 