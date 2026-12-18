class calculator:
    def Add(self, num1, num2):
        return f"Addition = {num1 + num2:.2f}"
    
    def Subtraction(self, num1, num2):
        return f"Subtraction = {num1 - num2:.2f}"
    
    def Multiplication(self, num1, num2):
        return f"Multiplication = {num1 * num2:.2f}"
    
    def Divide(self, num1, num2):
        if num2 == 0:
            return "Error: Division by zero is not allowed."
        else:
            return f"Division = {num1 / num2:.2f}"
        
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

calc = calculator()
print(calc.Add(num1, num2))
print(calc.Subtraction(num1, num2))
print(calc.Multiplication(num1, num2))
print(calc.Divide(num1, num2))