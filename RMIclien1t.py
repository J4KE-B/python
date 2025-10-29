import Pyro5.api

def start_client():
    try:
        # 1. Locate the Name Server and retrieve the URI of the remote object
        name = "concatenator.service"
        
        # Use a Proxy to talk to the remote object
        # The Proxy uses the Name Server to find the object's location
        concatenator = Pyro5.api.Proxy(f"PYRONAME:{name}")

        print(f"Successfully connected to remote object: {name}")

        # 2. Submit strings for remote computation (RMI)
        string_a = input("Enter first string: ")
        string_b = input("Enter second string: ")
        
        # Call the remote method as if it were local
        result = concatenator.concatenate_strings(string_a, string_b)

        print("\n--- Remote Computation Result ---")
        print(f"Input Strings: '{string_a}' + '{string_b}'")
        print(f"Concatenated Result: '{result}'")
        print("---------------------------------")
        
    except Exception as e:
        print(f"Error during RMI: {e}")
        print("Ensure the Pyro Name Server and the Concatenator Daemon are running.")

if __name__ == "__main__":
    start_client()