#Implement a class named Student with appropriate attributes and methods.

class Student:
    def __init__(self, name, age, student_id):
        self.name = name
        self.age = age
        self.student_id = student_id

    def display_info(self):
        print(f"Student Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Student ID: {self.student_id}")

    def update_age(self, new_age):
        self.age = new_age
        print(f"Age updated to: {self.age}")

    def update_student_id(self, new_student_id):
        self.student_id = new_student_id
        print(f"Student ID updated to: {self.student_id}")

# Example:
student1 = Student("Shravani", 20, "S12345")
student1.display_info()
student1.update_age(21)