#28 dec 2026

#CONDITIONAL STATEMENTS

#if-else statemnts
x=10
if x>0:
    print("x is positive")
else:
    print("x is negative")

age = 18
if age>=18:
    print("you are eligible to vote")
else:
    print("you are not eligible to vote")


#if -elif-else statemts
a=10
b=20
if a>b:
    print("a is greater than b")
elif a<b:
    print("a is smaller than b")
else:
    print("a is equal to b")
#----------------------------------------------------------------------------
marks = int(input("Enter your marks: "))

if marks >= 90:
    print("Grade A")

elif marks >= 75:
    print("Grade B")

elif marks >= 50:
    print("Grade C")

else:
    print("Fail")



#nested if sttatements
age =22
has_id = True
if age>=18:
    print("entry allowed")
    if has_id:
        print("ID verified")
    else:
        print("ID is required")
else:
    print("entry denied")

                                #OR

age = int(input("enter your age: "))

has_id = bool(int(input("Do you have id (1 for yes , 0 for no): ")))

if age>=18:
    print("entry allowed")
    if has_id:
        print("ID verified")
    else:
        print("ID is required")
else:
    print("entry denied")


#Even or odd number

num = int(input("Enter a number: "))
if num%2 == 0:
    print(num, "is an even number.")
else:
    print(num, "is an odd number.")

# Even numbers are divisible by 2.
# % calculates the remainder.
# If the remainder is 0, the number is even.

#Largest of two numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
if a > b:
    print(a, "is the largest.")
elif b > a:
    print(b, "is the largest.")

else:
    print("Both numbers are equal")
