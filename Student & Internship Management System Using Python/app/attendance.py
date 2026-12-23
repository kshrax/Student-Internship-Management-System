
from storage import load_data, save_data
from datetime import date


# Mark attendance
def mark_attendance():

    print("\n--- Mark Attendance ---")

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

    status = input("Enter attendance (Present/Absent): ").strip().title()

    if status not in ["Present", "Absent"]:
        print("Invalid attendance status!")
        return

    attendance = load_data("attendance.json")

    record = {
        "student_id": student_id,
        "date": str(date.today()),
        "status": status
    }

    attendance.append(record)

    save_data("attendance.json", attendance)

    print("Attendance recorded successfully!")


# View attendance
def view_attendance():

    attendance = load_data("attendance.json")

    print("\n--- Attendance Records ---")

    if len(attendance) == 0:
        print("No attendance records found!")
        return

    for record in attendance:

        print("----------------------")
        print("Student ID:", record["student_id"])
        print("Date:", record["date"])
        print("Status:", record["status"])
