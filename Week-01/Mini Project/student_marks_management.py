print("Student Marks Management System")

name = input("Enter student name: ")
roll_no = input("Enter roll number: ")

subjects = ["Python", "DBMS", "Java"]

marks = []
total = 0

for subject in subjects:
    m = int(input("Enter marks for " + subject + ": "))
    marks.append(m)
    total = total + m

percentage = total / len(subjects)

if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 40:
    grade = "D"
else:
    grade = "F"

print("\n----- Student Result -----")

print("Name:", name)
print("Roll Number:", roll_no)

for i in range(len(subjects)):
    print(subjects[i], ":", marks[i])

print("Total Marks:", total)
print("Percentage:", percentage)
print("Grade:", grade)

if percentage >= 40:
    print("Result: Pass")
else:
    print("Result: Fail")
