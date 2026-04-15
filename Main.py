# Student Grade Management System

students = {}

def add_student():
    name = input("Enter student name: ")
    grades = []
    count = int(input("How many grades? "))

    for i in range(count):
        grade = float(input(f"Enter grade {i + 1}: "))
        grades.append(grade)

    students[name] = grades
    print("Student added successfully.\n")

def calculate_average(grades):
    return sum(grades) / len(grades)

def display_students():
    if not students:
        print("No students found.\n")
        return

    for name, grades in students.items():
        avg = calculate_average(grades)
        print(f"Name: {name}")
        print(f"Grades: {grades}")
        print(f"Average: {avg:.2f}\n")

def save_to_file():
    with open("students.txt", "w") as file:
        for name, grades in students.items():
            avg = calculate_average(grades)
            file.write(f"{name} | Grades: {grades} | Average: {avg:.2f}\n")
    print("Data saved to students.txt\n")

def menu():
    while True:
        print("1. Add student")
        print("2. Display students")
        print("3. Save to file")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            save_to_file()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")

menu()
