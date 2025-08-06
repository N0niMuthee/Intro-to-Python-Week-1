# Simple Python Calculator (Hardcoded for 17 + 3)
def simple_calculator():
    """
    A simple calculator that demonstrates 17 + 3 = 20
    with proper error handling and clear output formatting.
    """
    print("Simple Calculator Demonstration")
    print("This example calculates: 17 + 3")
    
    # Hardcoded values for demonstration
    num1 = 17
    num2 = 3
    operation = '+'
    
    try:
        # Perform calculation based on operation
        if operation == '+':
            result = num1 + num2
        elif operation == '-':
            result = num1 - num2
        elif operation == '*':
            result = num1 * num2
        elif operation == '/':
            if num2 == 0:
                raise ZeroDivisionError("Division by zero is not allowed")
            result = num1 / num2
        else:
            raise ValueError("Invalid operation! Please use +, -, *, or /")
        
        # Format output (show as integer if whole number)
        formatted_result = int(result) if result.is_integer() else result
        
        # Display the calculation
        print(f"{num1} {operation} {num2} = {formatted_result}")
    
    except ZeroDivisionError as e:
        print(f"Error: {e}")
    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Run the calculator demonstration
if __name__ == "__main__":
    simple_calculator()