import xmlrpc.client

# Initialize the proxy connection to the remote server
proxy = xmlrpc.client.ServerProxy("http://localhost:8000/")

print("Select operation:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")

choice = input("Enter choice (1/2/3/4): ")
# Input prompts should only run if a valid choice is made, 
# but following your structure, they are placed before the check.
try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
except ValueError:
    print("Invalid number input. Exiting.")
    # Exits program if non-float input is given
    exit()

if choice == '1':
    print("Result:", proxy.add(num1, num2))
elif choice == '2':
    print("Result:", proxy.subtract(num1, num2))
elif choice == '3':
    print("Result:", proxy.multiply(num1, num2))
elif choice == '4':
    print("Result:", proxy.divide(num1, num2))
else:
    print("Invalid input")