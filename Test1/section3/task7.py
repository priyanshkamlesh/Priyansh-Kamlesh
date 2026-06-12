""""Create an Employee File System: (3 Marks)
• Create 'employees.txt' with 3 employees
• Read the file and print
• Append 2 more employees
• Read updated file
• Delete the file and verify using os.path.exists()"""

import os

file = open("employees.txt", "w")
file.write("Rahul \n Priya \n Rohan \n")
file.close()

file = open("employees.txt", "r")
print("Employees:")
print(file.read())
file.close()

file = open("employees.txt", "a")
file.write("Sneha \n Amit \n")
file.close()

file = open("employees.txt", "r")
print("Updated employees:")
print(file.read())
file.close()

os.remove("employees.txt")

if os.path.exists("employees.txt"):
    print("File exists")
else:
    print("File deleted")