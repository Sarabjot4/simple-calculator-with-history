def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error! Division by zero."
    return x / y

def display_history(history):
    if not history:
        print("\n--- No history yet ---")
    else:
        print("\n--- Calculation History ---")
        for entry in history:
            print(entry)

def calculator():
    history = []
    
    while True:
        print("\n=== Simple Calculator ===")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. View History")
        print("6. Exit")
        
        choice = input("Enter choice (1-6): ")
        
        if choice == '6':
            print("Goodbye!")
            break
            
        if choice == '5':
            display_history(history)
            continue
            
        if choice in ('1', '2', '3', '4'):
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
            except ValueError:
                print("Invalid input! Please enter numbers only.")
                continue
                
            if choice == '1':
                result = add(num1, num2)
                op = "+"
            elif choice == '2':
                result = subtract(num1, num2)
                op = "-"
            elif choice == '3':
                result = multiply(num1, num2)
                op = "*"
            elif choice == '4':
                result = divide(num1, num2)
                op = "/"
                
            # Print and log the result
            if isinstance(result, str): # Handles division by zero message
                print(result)
            else:
                calculation_string = f"{num1} {op} {num2} = {result}"
                print(f"Result: {calculation_string}")
                history.append(calculation_string)
        else:
            print("Invalid Choice! Please select a valid option.")

# Run the program
if __name__ == "__main__":
    calculator()
