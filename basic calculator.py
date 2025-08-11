def calculator():
    print("Basic Calculator Program")
    print("Available operations: +, -, *, /")
    
    try:
        # Using fixed numbers 8 and 2 as per request
        num1 = 8
        num2 = 2
        
        operation = input(f"Enter the operation for {num1} and {num2} (+, -, *, /): ")
        
        # Perform calculation
        if operation == '+':
            result = num1 + num2
        elif operation == '-':
            result = num1 - num2
        elif operation == '*':
            result = num1 * num2
        elif operation == '/':
            if num2 == 0:
                print("Error: Division by zero!")
                return
            result = num1 / num2
        else:
            print("Invalid operation. Please use: +, -, *, /")
            return
        
        # Display result
        print(f"{num1} {operation} {num2} = {result}")
    
    except Exception as e:
        print(f"An error occurred: {e}")

# Run the calculator
calculator()
8 + 2 = 10
8 - 2 = 6
8 * 2 = 16
8 / 2 = 4.0
