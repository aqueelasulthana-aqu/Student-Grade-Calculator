# Student Grade Calculator
# Calculates total marks, percentage, and grade for 5 students

students = []

# Grade calculation function
def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


print("====================================")
print("       STUDENT GRADE CALCULATOR")
print("====================================")

# Take details for 5 students
for i in range(5):
    print("\nEnter details for Student", i + 1)

    name = input("Enter student name: ")

    marks = []

    for subject in ("English", "Maths", "Science", "Computer", "Social"):
        mark = float(input("Enter marks in " + subject + ": "))
        marks.append(mark)

    total = sum(marks)
    percentage = total / 5
    grade = calculate_grade(percentage)

    # Dictionary storing one student's data
    student = {
        "name": name,
        "marks": marks,
        "total": total,
        "percentage": percentage,
        "grade": grade
    }

    students.append(student)


# Display results
print("\n\n====================================")
print("          STUDENT RESULTS")
print("====================================")

for student in students:
    print("\nName       :", student["name"])
    print("Marks      :", student["marks"])
    print("Total      :", student["total"], "/ 500")
    print("Percentage :", student["percentage"], "%")
    print("Grade      :", student["grade"])

# Set to store all grades
grades = set()

for student in students:
    grades.add(student["grade"])

print("\n====================================")
print("Grades obtained:", grades)
print("====================================")