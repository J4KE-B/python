import socket
import threading

HOST = '127.0.0.1'
PORT = 65432

def handle_client(conn, addr):
    print(f"Connected by {addr}")
    
    with conn:
        while True:
            try:
                data = conn.recv(1024)
                if not data:
                    print(f"{addr} client discoonected")
                    break
                
                msg = data.decode('utf-8')
                print(f"{addr}: {msg}")
                
                if msg.strip().upper() == 'OK':
                    print(f"{addr}: sent OK,closing")
                    break
                
                response = f"Server received: {msg}"
                conn.sendall(response.encode('utf-8'))
                
            except Exception as e:
                print(f"An error {addr}:{e}")
                break
            
        print(f"{addr} thread finished")
        
        
def start_server():
    with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
        s.bind((HOST,PORT))
        s.listen()
        print(f"Server started  on {HOST}:{PORT}")
        
        while True:
            
            conn, addr = s.accept()
            
            thread = threading.Thread(target=handle_client, args=(conn,addr))
            
            thread.start()
            
            print(f"Active connections: {threading.active_count()-1}")
            
if __name__ == "__main__":
    start_server()
            
            
            
            
        