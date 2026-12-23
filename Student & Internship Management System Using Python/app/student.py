
from storage import load_data, save_data


# Register a new student
def register_student():

    print("\n--- Student Registration ---")

    student_id = input("Enter Student ID: ").strip()

    students = load_data("students.json")

    # Check if ID already exists
    for student in students:

        if student["id"] == student_id:
            print("Student ID already exists!")
            return

    name = input("Enter Name: ").strip()
    email = input("Enter Email: ").strip()
    course = input("Enter Course: ").strip()

    if not student_id or not name or not email or not course:
        print("All fields are required!")
        return

    student = {
        "id": student_id,
        "name": name,
        "email": email,
        "course": course
    }

    students.append(student)

    save_data("students.json", students)

    print("Student registered successfully!")


# Display all students
def view_students():

    students = load_data("students.json")

    print("\n--- Student Records ---")

    if len(students) == 0:
        print("No students found!")
        return

    for student in students:

        print("----------------------")
        print("ID:", student["id"])
        print("Name:", student["name"])
        print("Email:", student["email"])
        print("Course:", student["course"])


# Search student
def search_student():

    student_id = input("Enter Student ID: ").strip()

    students = load_data("students.json")

    for student in students:

        if student["id"] == student_id:

            print("\nStudent Found!")
            print("Name:", student["name"])
            print("Email:", student["email"])
            print("Course:", student["course"])

            return

    print("Student not found!")


# Update student
def update_student():

    student_id = input("Enter Student ID: ").strip()

    students = load_data("students.json")

    for student in students:

        if student["id"] == student_id:

            print("Leave blank to keep the old information.")

            name = input("Enter new name: ").strip()
            email = input("Enter new email: ").strip()
            course = input("Enter new course: ").strip()

            if name:
                student["name"] = name

            if email:
                student["email"] = email

            if course:
                student["course"] = course

            save_data("students.json", students)

            print("Student updated successfully!")
            return

    print("Student not found!")


# Delete student
def delete_student():

    student_id = input("Enter Student ID: ").strip()

    students = load_data("students.json")

    for student in students:

        if student["id"] == student_id:

            students.remove(student)

            save_data("students.json", students)

            print("Student deleted successfully!")
            return

    print("Student not found!")
