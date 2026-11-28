# Name: Mariella Ovido
# Section: IV-BSIT C
# Activity: P5 - Student Information File System

students = []
filename = "students.txt"


def load_records():
    try:
        with open(filename, "r") as file:
            for line in file:
                data = line.strip().split("|")

                if len(data) == 4:
                    students.append(data)

    except FileNotFoundError:
        print("students.txt not found. Starting with empty records.")


def save_records():
    with open(filename, "w") as file:
        for student in students:
            file.write("|".join(student) + "\n")


def add_student():
    student_id = input("Enter Student ID: ")
    full_name = input("Enter Full Name: ")
    course_section = input("Enter Course/Section: ")

    try:
        average = float(input("Enter General Average: "))
    except ValueError:
        print("Invalid average. Numbers only.")
        return

    students.append([
        student_id,
        full_name,
        course_section,
        str(average)
    ])

    save_records()

    print("Student record saved successfully.")


def display_students():
    if len(students) == 0:
        print("No records found.")
        return

    print("\n===== STUDENT RECORDS =====")

    for student in students:
        print(f"ID: {student[0]}")
        print(f"Name: {student[1]}")
        print(f"Course/Section: {student[2]}")
        print(f"Average: {student[3]}")
        print("--------------------------")


def search_student():
    search_id = input("Enter Student ID to search: ")

    for student in students:
        if student[0] == search_id:
            print("\nRecord Found")
            print(f"ID: {student[0]}")
            print(f"Name: {student[1]}")
            print(f"Course/Section: {student[2]}")
            print(f"Average: {student[3]}")
            return

    print("Student not found.")


def update_student():
    search_id = input("Enter Student ID to update: ")

    for student in students:

        if student[0] == search_id:

            print("\nCurrent Information")
            print(student)

            student[1] = input("New Full Name: ")
            student[2] = input("New Course/Section: ")

            try:
                student[3] = str(
                    float(input("New General Average: "))
                )

            except ValueError:
                print("Invalid average.")
                return

            save_records()

            print("Student updated successfully.")
            return

    print("Student not found.")


def main():

    load_records()

    while True:

        print("\n===== STUDENT FILE SYSTEM =====")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student By ID")
        print("4. Update Student")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            display_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            print("Program closed.")
            break

        else:
            print("Invalid menu choice.")


main()

