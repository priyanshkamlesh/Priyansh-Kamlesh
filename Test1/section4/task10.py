students = {
    "Rahul": {"age": 20, "marks": 85},
    "Priya": {"age": 21, "marks": 90},
    "Rohan": {"age": 19, "marks": 78}
}

students["Sneha"] = {"age": 20, "marks": 92}
students["Rahul"]["marks"] = 88

del students["Rohan"]

print("Priya" in students)

for key in students:
    print("Key:", key)

for value in students.values():
    print("Value:", value)

for key, value in students.items():
    print("Item:", key, value)

names = list(students.keys())
print("Student names:", names)