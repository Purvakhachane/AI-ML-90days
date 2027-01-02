# Student Information System

student = {
    "name": "Purva",
    "age": 21,
    "branch": "CSE",
    "marks": [85, 90, 88, 95]
}

print("Student Name:", student["name"])
print("Age:", student["age"])
print("Branch:", student["branch"])

print("Marks:", student["marks"])

total = sum(student["marks"])
average = total / len(student["marks"])

print("Total Marks:", total)
print("Average Marks:", average)