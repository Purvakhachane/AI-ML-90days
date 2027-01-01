#30 december 2026

#loop statement

for i in range(10):
    print("purva")

#multiplication table

number = int(input("enter a number: "))
for j in range(1,11):
    print(number,"*",j,"=",number*j)


num= 5
print(num)

#range function
a=10
b=20
print(a==b)

#range(stop)
for i in range(5):
    print(i)
print("-------------------------")
#range(start, stop)
for i in range(5,10):
    print(i)
print("-------------------------")
#range(start, stop, step)
for i in range(5,20,2):
    print(i)

#while statements

i=1
while i<=10:
    print(i)
    i=i+1

print("------------------------------")
#BREAK STATEMENTS
for i in range (1,11):
    if i==5:
        break
    print(i)

print("------------------------------")

#continue statements
for i in range (1,11):
    if i==5:
        continue
    print(i)
