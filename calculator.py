def simple_calculator():
    """
    A simple command-line calculator that performs basic arithmetic operations.
    """
    print("--- Simple Calculator ---")
    
    # --- Get User Input ---
    try:
        # Get the first number and convert it to a float.
        num1 = float(input("Enter the first number: "))
        
        # Get the second number and convert it to a float.
        num2 = float(input("Enter the second number: "))
        
        # Get the desired operation from the user.
        operator = input("Enter an operator (+, -, *, /): ")

    except ValueError:
        # Handle cases where the input cannot be converted to a number.
        print("\nError: Invalid input. Please enter valid numbers.")
        return

    # --- Perform Calculation Based on Operator ---
    result = None
    if operator == '+':
        result = num1 + num2
    elif operator == '-':
        result = num1 - num2
    elif operator == '*':
        result = num1 * num2
    elif operator == '/':
        # Handle the division by zero error.
        if num2 == 0:
            print("\nError: Cannot divide by zero.")
            return
        else:
            result = num1 / num2
    else:
        # Handle cases where an invalid operator is entered.
        print("\nError: Invalid operator. Please use +, -, *, or /.")
        return

    # --- Display the Result ---
    # The f-string formats the output neatly.
    print(f"\nResult: {num1} {operator} {num2} = {result}")


# --- Run the Program ---
if __name__ == "__main__":
    simple_calculator()