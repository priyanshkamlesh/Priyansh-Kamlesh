try:
    with open("report.txt", "w") as file:
        file.write("Rahul-85\n")
        file.write("Priya-90\n")
        file.write("Rohan-78\n")
        file.write("Sneha-92\n")
        file.write("Amit-65\n")

    with open("report.txt", "r") as file:
        for line in file:
            name, marks = line.strip().split("-")
            marks = int(marks)

            if marks > 80:
                print(name, marks)

except FileNotFoundError:
    print("File not found.")

finally:
    print("Report process completed.")