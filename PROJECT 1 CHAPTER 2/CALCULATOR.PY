HEADING = "CALCULATOR"
print(HEADING.center(50, "-"))


A = "enter the expression you want to calculate (or type 'exit' to quit): "
print(A)

def calculator():
    while True:
        expr = input(A)
        if expr.lower() == "exit":
            print("Exiting the calculator. Goodbye!")
            break
        try:
            result = eval(expr)
            print(f"Result: {result}")
        except Exception as e:
            print(f"Error: {e}. Please enter a valid expression.")
             