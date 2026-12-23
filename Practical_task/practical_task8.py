#Create functions to calculate student marks, percentage, and grades.

def calculate_marks(marks):
    total_marks = sum(marks)
    return total_marks          

def calculate_percentage(marks, total_marks):
    percentage = (total_marks / (len(marks) * 100)) * 100
    return percentage

def calculate_grade(percentage):
    if percentage >= 90:
        return 'A'
    elif percentage >= 80:
        return 'B'
    elif percentage >= 70:
        return 'C'
    elif percentage >= 60:
        return 'D'
    else:
        return 'F'

marks = [85, 90, 78, 92, 88]
total_marks = calculate_marks(marks)
percentage = calculate_percentage(marks, total_marks)
grade = calculate_grade(percentage)
print("Total Marks:", total_marks)
print("Percentage:", percentage)
print("Grade:", grade)
