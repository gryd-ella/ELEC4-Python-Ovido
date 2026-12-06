# Name: Mariella Ovido
# Section: IV-BSIT C
# Activity: P8 - Inheritance and Polymorphism


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hello, I am {self.name} and I am {self.age} years old.")


class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course

    def introduce(self):
        print(
            f"Hello, I am {self.name}, "
            f"a {self.course} student, and I am {self.age} years old."
        )


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def introduce(self):
        print(
            f"Hello, I am {self.name}, "
            f"a teacher of {self.subject}, and I am {self.age} years old."
        )


# Create objects
student1 = Student("Mariella Ovido", 25, "BSIT")
student2 = Student("Juan Cruz", 21, "BSCS")
teacher1 = Teacher("Mr. Ferrer", 34, "Python Programming")

# Demonstrate polymorphism
people = [student1, student2, teacher1]

print("===== INHERITANCE AND POLYMORPHISM DEMO =====\n")

for person in people:
    person.introduce()


"""
This program demonstrates inheritance because the Student and Teacher
classes inherit the attributes and methods of the Person class.
The child classes use super().__init__() to initialize the common
attributes inherited from Person.
Polymorphism is shown through the introduce() method because each child
class overrides it and provides a different implementation.
When introduce() is called inside the loop, Python automatically uses
the correct version of the method depending on the object's class.
"""

