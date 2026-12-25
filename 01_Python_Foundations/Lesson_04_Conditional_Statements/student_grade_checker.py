print("===== STUDENT GRADE CHECKER =====")

name = input("Enter student name: ")
score = int(input("Enter Examination score:"))

print("\n===== EXAMINATION RESULT =====")

# if score < 0 or score > 100:
#     grade = 'Unknown'
#     remark = 'Nil'
#     print("Invalid score. Please enter a score between 0 and 100.")
if score >= 70 :
    grade = 'A'
    remark = 'Excellent'
elif score >= 60:
    grade = 'B'
    remark = 'Very Good'
elif score >= 50:
    grade = 'C'
    remark = 'Good'
elif score >= 45:
    grade = 'D'
    remark = 'Fair'
elif score >= 40:
    grade = 'E'
    remark = 'Pass'
elif score >= 0:
    grade = 'F'
    remark = 'Fail'


if score > 0 and score < 100:
    print("Student Name: ", name)
    print("Score: ", score)
    print("Grade: ", grade)
    print("Remark: ", remark)
else:    
    print("Invalid score! Enter a score between 0 and 100.")
