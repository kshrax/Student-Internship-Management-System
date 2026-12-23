
from storage import initialize_files

from student import (
    register_student,
    view_students,
    search_student,
    update_student,
    delete_student
)

from internship import (
    register_internship,
    view_internships
)

from attendance import (
    mark_attendance,
    view_attendance
)

from performance import (
    add_performance,
    view_performance
)


# Initialize JSON files
initialize_files()


# Main menu
def main_menu():

    while True:

        print("\n====================================")
        print(" STUDENT & INTERNSHIP MANAGEMENT")
        print("====================================")

        print("1. Register Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Register Internship")
        print("7. View Internships")
        print("8. Mark Attendance")
        print("9. View Attendance")
        print("10. Add Student Performance")
        print("11. View Performance")
        print("12. Exit")

        choice = input("\nEnter your choice: ").strip()
        print("DEBUG:", repr(choice))

        if choice == "1":
            register_student()

        elif choice == "2":
            view_students()
            input("\nPress Enter to return to menu...")


        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            register_internship()

        elif choice == "7":
            view_internships()
            input("\nPress Enter to return to menu...")

        elif choice == "8":
            mark_attendance()

        elif choice == "9":
            view_attendance()
            input("\nPress Enter to return to menu...")

        elif choice == "10":
            add_performance()

        elif choice == "11":
            view_performance()
            input("\nPress Enter to return to menu...")

        elif choice == "12":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice! Please try again.")


# Run application
if __name__ == "__main__":
    main_menu()
