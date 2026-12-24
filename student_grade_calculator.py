name = input("Enter student name: ")
subjects = ["Tamil", "English", "Maths", "Science", "Computer"]
marks = []

for subject in subjects:
    mark = int(input("Enter " + subject + " mark: "))
    marks.append(mark)

total = sum(marks)
average = total / 5
print("\nStudent Name:", name)
print("Marks:", marks)
print("Total:", total)
print("Average:", average)
if average >= 90:
    grade = "A+"
elif average >= 80:
    grade = "A"
elif average >= 70:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 50:
    grade = "D"
else:
    grade = "Fail"

print("Grade:", grade)
if all(mark >= 35 for mark in marks):
    print("Result: PASS")
else:
    print("Result: FAIL")