students = ["Rahul", "Priya", "Rohan", "Sneha", "Amit"]

students.append("Neha")
students.insert(2,"Vijay")

students.remove("Rohan")
students.pop(0)

students.sort()
print("Sorted list:", students)

students.reverse()
print("Reverse list:", students)

print("First 3 students:", students[:3])