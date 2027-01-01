#31 december 2026

#string
name="Purva"
city="ahmedabad"
pincode="349349"

#creating the strings
message = """Hello!
Welcome to Python.
Let's learn coding."""
print(message)

#concatenation in strings 
first_name="purva"
last_name="khachane"

full_name = first_name + "" + last_name
print(full_name)

age = 21
print("My age is " + str(age))

name = "purva"
print(name[-3:-1])

nme = "PURVA"

print(nme[1:4])  # URV
print(nme[:3])   # PUR
print(nme[2:])   # RVA
print(nme[:])    # PURVA

naame= "purva khachane"
print(name.upper())
print(name.title())
print(name.capitalize())

print(len(naame))


#f-string - allows to insert variable directly into a string

name = "purva"
age = 21
print(f"My name is {name} and my age is {age}")


print=("---------------------")

#datastructures in ppython

#list
colors = ["red", "blue","green","purple"]
print(colors)