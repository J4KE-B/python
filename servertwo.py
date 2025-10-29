import socket
import threading

HOST ='127.0.0.1'
PORT = 65432

# --- 1. Receiving Thread Function ---
def recv_msg(conn, addr):
    """Handles continuous message reception from the client."""
    with conn:
        while True:
            try:
                data = conn.recv(1024)
                
                if not data:
                    print(f"\n[Receiver] Closing {addr}: Client disconnected.")
                    break
                
                msg = data.decode('utf-8')
                print(f"\nClient: {msg}") # Print message
                
                if msg.strip().upper() == 'OK':
                    print(f"[Receiver] Closing {addr} after 'OK'.")
                    # Break the loop, conn.close() will happen automatically 
                    # when the 'with conn' block exits.
                    break 
                
            except Exception as e:
                # This often catches errors when the connection is closed by the main thread.
                print(f"\n[Receiver] Error with {addr}: {e}")
                break
            
# --- 2. Main Server Logic (Listening and Sending) ---
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    # Add SO_REUSEADDR for reliable restarts
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1) 
    s.bind((HOST,PORT))
    s.listen(1)
    
    print(f"Server listening on {HOST}:{PORT}") 
    
    while True:
        try:
            print("\nWaiting for a connection...")
            conn, addr = s.accept()
            print(f"Connection established with {addr}")
            
            # Start the Receiving Thread (FIXED: Added parentheses to start())
            recv_thread = threading.Thread(target = recv_msg, args = (conn,addr))
            recv_thread.daemon = True
            recv_thread.start() 
            
            # Main thread handles sending (FIXED: Added input() function)
            while True:
                server_input = input("Server: ") # <-- FIX: Now waits for user input
                
                # Send message
                conn.sendall(server_input.encode('utf-8'))
                
                if server_input.strip().upper() == 'OK':
                    print("[Sender] Sent OK, closing connection.")
                    conn.close()
                    break
                    
        except Exception as e:
            # Catches errors when the connection is closed or thread fails
            print(f"\n[Main Loop] Session ended or error occurred: {e}") 
            # The server loops back to s.accept() to wait for the next client.