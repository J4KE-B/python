import Pyro5.api

# 1. Define the Remote Object (The actual "Server" implementation)
@Pyro5.api.expose
class Concatenator:
    """A remote object offering a string concatenation method."""
    def concatenate_strings(self, string1, string2):
        print(f"Server received: '{string1}' and '{string2}'")
        return string1 + string2

# 2. Start the Name Server and the Daemon
def start_server():
    # Start the Pyro Name Server (needs to run separately or embedded)
    # For simplicity, we'll embed the Name Server here.
    nameserver_thread = Pyro5.api.start_ns() 
    
    # Create the Daemon (listens for remote calls)
    daemon = Pyro5.api.Daemon()
    
    # Register the Concatenator class as a remote object
    uri = daemon.register(Concatenator, "concatenator.service")

    print(f"Ready. Object URI: {uri}")
    print("Name Server and Daemon running. Waiting for remote calls...")
    
    # Start the event loop (this blocks the program)
    daemon.requestLoop()

if __name__ == "__main__":
    start_server()