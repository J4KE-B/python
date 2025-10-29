from xmlrpc.server import SimpleXMLRPCServer

HOST = '127.0.0.1'
PORT = 8000

def add(x,y):
    return x+y

def subtract(x,y):
    return x-y

def multiply(x,y):
    return x*y

def divide(x,y):
    if y == 0:
        raise ValueError("Cant divide by zero")
    return x/y

server = SimpleXMLRPCServer((HOST,PORT))
print(f"Server is running on {HOST}:{PORT}")

server.register_function(add, "add")
server.register_function(subtract, "subtract")
server.register_function(multiply, "multiply")
server.register_function(divide, "divide")

server.serve_forever()