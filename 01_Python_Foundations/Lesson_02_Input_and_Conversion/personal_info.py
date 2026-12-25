# Personal Information & Age Calculator

print("===== PERSONAL INFORMATION SYSTEM =====")

#Collect user information
name = input("Enter your name: ")
age = int(input("Enter your current age: "))

# Perform calculation
future_age = age + 5

#Display information
print("\n===== YOUR PROFILE =====")
print("Name:", name)
print("Current age:", age)
print("Age after five years:", future_age)

#Display data types
print("\n===== DATA TYPES =====")
print("Name:", type(name))
print("Age:", type(age))
print("Future age:", type(future_age))

print("\nThank you for using this program!")