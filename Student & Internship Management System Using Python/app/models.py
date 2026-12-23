
from datetime import datetime


class Person:
    """Base class representing a person."""

    def __init__(self, name, email, phone):
        self.name = name
        self.email = email
        self.phone = phone

    def display_details(self):
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Phone: {self.phone}")


class Student(Person):
    """Student class inheriting from Person."""

    def __init__(self, student_id, name, email, phone,
                 course, year):

        super().__init__(name, email, phone)

        self.student_id = student_id
        self.course = course
        self.year = year
        self.registration_date = datetime.now().strftime("%Y-%m-%d")

    def display_details(self):
        print("\n----- STUDENT DETAILS -----")
        print(f"Student ID: {self.student_id}")
        super().display_details()
        print(f"Course: {self.course}")
        print(f"Year: {self.year}")
        print(f"Registration Date: {self.registration_date}")

    def to_dict(self):
        return {
            "id": self.student_id,
            "name": self.name,
            "email": self.email,
            "phone": self.phone,
            "course": self.course,
            "year": self.year,
            "registration_date": self.registration_date
        }


class Internship:
    """Class representing an internship program."""

    def __init__(self, internship_id, title,
                 company, duration):

        self.internship_id = internship_id
        self.title = title
        self.company = company
        self.duration = duration

    def display_details(self):
        print(f"\nInternship ID: {self.internship_id}")
        print(f"Title: {self.title}")
        print(f"Company: {self.company}")
        print(f"Duration: {self.duration}")

    def to_dict(self):
        return {
            "id": self.internship_id,
            "title": self.title,
            "company": self.company,
            "duration": self.duration
        }
