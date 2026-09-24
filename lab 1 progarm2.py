# Percentage and Grade Calculator

total_marks = float(input("Enter Total Marks: "))
obtained_marks = float(input("Enter Obtained Marks: "))

percentage = (obtained_marks / total_marks) * 100

print("Percentage:", percentage, "%")

if percentage >= 90:
    grade = "A"
    print("Grade:", grade)
    print("Outstanding")
elif percentage >= 80:
    grade = "B"
    print("Grade:", grade)
elif percentage >= 70:
    grade = "C"
    print("Grade:", grade)
elif percentage >= 60:
    grade = "D"
    print("Grade:", grade)
else:
    grade = "F"
    print("Grade:", grade)