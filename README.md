# Student & Internship Management System

A menu-driven, command-line application developed using Python to manage student records, internship details, attendance, and student performance.

## About the Project

The Student & Internship Management System is a Python-based project designed to simplify basic student and internship record management.

The application allows users to register students, view and update student information, manage internship details, record attendance, and maintain student performance records.

All records are stored locally using JSON files, so the information remains available even after the application is closed.

## Features

### 1. Student Management
- Register new students.
- View all registered students.
- Search students using Student ID.
- Update student information.
- Delete student records.

### 2. Internship Management
- Register internship programs.
- View available internships.
- Store internship title, company name, and duration.

### 3. Attendance Management
- Mark student attendance as Present or Absent.
- Automatically record the attendance date.
- View attendance records.

### 4. Performance Management
- Add student marks.
- Calculate percentage.
- Assign grades based on marks.
- View student performance records.

### 5. Data Storage
- Store records using JSON files.
- Automatically create data files when the application starts.
- Retain records between application sessions.

## Technologies Used

- **Programming Language:** Python
- **Data Storage:** JSON
- **Modules:** `json`, `os`, `datetime`
- **Interface:** Command-Line Interface (CLI)
- **Editor:** Visual Studio Code

## Project Structure

```text
Student_Management_System/
│
├── practicals/
│   ├── 01_personal_information.py
│   ├── 02_arithmetic_operations.py
│   ├── 03_even_odd.py
│   ├── 04_largest_number.py
│   ├── 05_multiplication_table.py
│   ├── 06_string_palindrome.py
│   ├── 07_crud_operations.py
│   ├── 08_student_grades.py
│   ├── 09_student_class.py
│   ├── 10_inheritance_polymorphism.py
│   ├── 11_file_handling.py
│   ├── 12_exception_handling.py
│   └── 13_menu_driven.py
│
├── app/
│   ├── main.py
│   ├── storage.py
│   ├── student.py
│   ├── internship.py
│   ├── attendance.py
│   ├── performance.py
│   │
│   └── data/
│       ├── students.json
│       ├── internships.json
│       ├── attendance.json
│       └── performance.json
│
├── screenshots/
│
└── README.md
```

## Installation and Execution

### Prerequisites

- Python 3.x
- Visual Studio Code or any Python-supported editor.

No external Python libraries are required.

### Steps to Run

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**2. Navigate to the project folder**

```bash
cd Student_Management_System
```

**3. Navigate to the application folder**

```bash
cd app
```

**4. Run the application**

```bash
python main.py
```

## Application Menu

After running the application, the following menu is displayed:

```text
====================================
 STUDENT & INTERNSHIP MANAGEMENT
====================================

1. Register Student
2. View Students
3. Search Student
4. Update Student
5. Delete Student
6. Register Internship
7. View Internships
8. Mark Attendance
9. View Attendance
10. Add Student Performance
11. View Performance
12. Exit

Enter your choice:
```

Enter the corresponding number to perform an operation.

## Data Storage

The application uses JSON files to store information locally.

| File | Purpose |
|---|---|
| students.json | Student details |
| internships.json | Internship information |
| attendance.json | Attendance records |
| performance.json | Marks and grades |

The application automatically creates these files if they do not exist.

## Python Concepts Implemented

This project demonstrates the following Python programming concepts:

- Variables and data types
- User input and output
- Conditional statements
- Loops
- Functions
- Lists and dictionaries
- CRUD operations
- Classes and objects
- File handling
- JSON data storage
- Exception handling
- Menu-driven programming

## Learning Outcomes

Through this project, I gained practical experience in:

- Developing a menu-driven Python application.
- Managing records using lists and dictionaries.
- Implementing Create, Read, Update, and Delete operations.
- Working with file handling and JSON.
- Organizing Python code into multiple modules.
- Handling user input and exceptions.

## Author

**Shravani Kadu**

Artificial Intelligence and Data Science Engineering Student

## License

This project was developed for educational and internship purposes.