
from storage import load_data, save_data


# Add student marks
def add_performance():

    print("\n--- Student Performance ---")

    student_id = input("Enter Student ID: ").strip()

    students = load_data("students.json")

    student_found = False

    for student in students:

        if student["id"] == student_id:
            student_found = True
            break

    if not student_found:
        print("Student not found!")
        return

    try:

        marks = float(input("Enter marks out of 100: "))

        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100!")
            return

        percentage = marks

        if percentage >= 90:
            grade = "A"

        elif percentage >= 75:
            grade = "B"

        elif percentage >= 60:
            grade = "C"

        elif percentage >= 40:
            grade = "D"

        else:
            grade = "F"

        performance = load_data("performance.json")

        record = {
            "student_id": student_id,
            "marks": marks,
            "percentage": percentage,
            "grade": grade
        }

        performance.append(record)

        save_data("performance.json", performance)

        print("\nPerformance saved successfully!")
        print("Percentage:", percentage, "%")
        print("Grade:", grade)

    except ValueError:
        print("Please enter valid marks!")


# View performance
def view_performance():

    performance = load_data("performance.json")

    print("\n--- Performance Records ---")

    if len(performance) == 0:
        print("No performance records found!")
        return

    for record in performance:

        print("----------------------")
        print("Student ID:", record["student_id"])
        print("Marks:", record["marks"])
        print("Percentage:", record["percentage"])
        print("Grade:", record["grade"])
