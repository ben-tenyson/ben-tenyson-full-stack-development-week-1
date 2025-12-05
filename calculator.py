class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        try:
            return a / b
        except ZeroDivisionError:
            return "Error: Division by zero"

def test_calculator():
    calc = Calculator()
    # Test add
    assert calc.add(2, 3) == 5
    # Test subtract
    assert calc.subtract(5, 3) == 2
    # Test multiply
    assert calc.multiply(2, 3) == 6
    # Test divide
    assert calc.divide(6, 2) == 3
    # Test division by zero
    assert calc.divide(6, 0) == "Error: Division by zero"
    print("All tests passed!")

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == 'test':
        test_calculator()
    else:
        calc = Calculator()
        while True:
            print("Choose operation: 1.Add 2.Subtract 3.Multiply 4.Divide 5.Exit")
            choice = input("Enter choice: ")
            if choice == '5':
                break
            if choice in ['1', '2', '3', '4']:
                try:
                    num1 = float(input("Enter first number: "))
                    num2 = float(input("Enter second number: "))
                except ValueError:
                    print("Invalid input")
                    continue
                if choice == '1':
                    result = calc.add(num1, num2)
                elif choice == '2':
                    result = calc.subtract(num1, num2)
                elif choice == '3':
                    result = calc.multiply(num1, num2)
                elif choice == '4':
                    result = calc.divide(num1, num2)
                print(f"Result: {result}")
            else:
                print("Invalid choice")
