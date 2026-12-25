print("===== STUDENT INFORMATION SYSTEM =====")

#Collect User Information
name = input("Enter student's full name: ")
age = int(input("Enter student's age: "))
height = float(input("Enter student's height: "))
school = input("Enter student's school: ")
admission_num = input("Enter admission number: ")
fav_subject = input("Enter favourite subject: ")

print("\n===== STUDENT INFORMATION =====")

print("Name: ", name)
print("Age: ", age)
print("Height: ", height)
print("School: ", school)
print("Admission Number: ", admission_num)
print("Favourite Subject: ", fav_subject)

print("\n===== DATA TYPES =====")

print("Name: ", type(name))
print("Age: ", type(age))
print("Height: ", type(height))
print("School: ", type(school))
print("Admission Number: ", type(admission_num))
print("Favourite Subject: ", type(fav_subject))