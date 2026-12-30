#25 dec 2026

# Simple Python Calculator

print("===== MY CALCULATOR =====")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Mathematical operations

addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2
division = num1 / num2

# Display results

print("\n===== RESULTS =====")

print("Addition:", addition)
print("Subtraction:", subtraction)
print("Multiplication:", multiplication)
print("Division:", division)

print("========================")


#conditional claculator
a=int(input("enter the first number:"))
b=int(input("enter the second number:"))
c=input("enter the operation (+, -, *, /):")

if c == "+":
    print("Result:", a + b)
elif c == "-":
    print("Result:", a - b)
elif c == "*":
    print("Result:", a * b)
elif c == "/":
    print("Result:", a / b)
else:
    print("Invalid operation")
    