# Student Marks Calculator

maths = float(input("Enter marks for Mathematics: "))
python_marks = float(input("Enter marks for Python: "))
chemistry = float(input("Enter marks for Chemistry: "))

total = maths + python_marks + chemistry
average = total / 3

if average >= 80:
    grade = "Grade A"
elif average >= 60:
    grade = "Grade B"
else:
    grade = "Grade C"

print("\n--- Result ---")
print(f"Total Marks: {total:.2f}")
print(f"Average Marks: {average:.2f}")
print(f"Grade: {grade}")
