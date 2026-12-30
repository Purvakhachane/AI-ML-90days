
# Python Operators Practice

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("\n--- Arithmetic Operators ---")
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)

if b != 0:
    print("Division:", a / b)
    print("Floor Division:", a // b)
    print("Remainder:", a % b)
else:
    print("Division by zero is not allowed.")

print("\n--- Comparison Operators ---")
print("Equal:", a == b)
print("Not Equal:", a != b)
print("Greater:", a > b)
print("Smaller:", a < b)

print("\n--- Logical Operators ---")
print("Both positive:", a > 0 and b > 0)
print("At least one positive:", a > 0 or b > 0)
print("First number is not positive:", not(a > 0))

#CALCULATE SQUARE OF 12
square = 12 ** 2
print("\n--- Square of 12 ---")
print("Square:", square)

#Check whether 50 is greater than 25.
print("\n--- Comparison of 50 and 25 ---")
if 50 > 25:
    print("50 is greater than 25.")

#Check whether "Python" exists in ["Java", "Python", "C"].
print("\n ---check fo python list ---")
languages= ["Java", "Python" , "C"]
if "Python" in languages:
    print("Python is in the list.")
