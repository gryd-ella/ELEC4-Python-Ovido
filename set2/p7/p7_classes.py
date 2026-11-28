# Name: Mariella Ovido
# Section: IV-BSIT C
# Activity: P7 - Student Management System with Classes
# Date: November 16, 2026


class Subject:
    def __init__(self, subject_code, subject_name):
        self.subject_code = subject_code
        self.subject_name = subject_name

    def display_subject(self):
        print(f"{self.subject_code} - {self.subject_name}")


class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.__grade = grade  # Private attribute

    def display_info(self):
        print(f"ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Grade: {self.__grade}")
        print("-" * 30)

    def update_name(self, new_name):
        self.name = new_name

    def get_grade(self):
        return self.__grade

    def set_grade(self, new_grade):
        if 0 <= new_grade <= 100:
            self.__grade = new_grade
            print(f"Grade updated to {new_grade}")
        else:
            print("Invalid grade. Grade must be between 0 and 100.")


class Section:
    def __init__(self, section_name):
        self.section_name = section_name
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def list_students(self):
        print(f"\nSection: {self.section_name}")
        print("=" * 30)

        for student in self.students:
            student.display_info()


# Create Subject Object
subject1 = Subject("ELEC4", "Python Programming")

print("SUBJECT INFORMATION")
print("=" * 30)
subject1.display_subject()

# Create Student Objects
student1 = Student("2024-001", "Mariella Ovido", 90)
student2 = Student("2024-002", "Maria Sinukuan", 85)
student3 = Student("2024-003", "Ann Thanga", 88)

# Update one student
print("\nUPDATING STUDENT RECORD")
print("=" * 30)

student2.update_name("Juan Dela Cruz")
student2.set_grade(92)

# Show invalid grade validation
student3.set_grade(120)

# Create Section Object
section = Section("IV-BSIT C")

# Add students to section
section.add_student(student1)
section.add_student(student2)
section.add_student(student3)

# Display all students
print("\nSTUDENT LIST")
section.list_students()

