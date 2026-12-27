print("===== FUNTION CALCULATOR =====")


# get numbers
first_num = float(input("Enter first number: "))
second_num = float(input("Enter second number: "))

# create functions
# def add_numbers(a, b):
#     print("Addition: ", a + b)
    
# def subtract_numbers(a, b):
#     print("Subtraction: ", a - b)
    
# def multiply_numbers(a, b):
#     print("Multiplication: ", a * b)
    
# def divide_numbers(a, b):
    
#     print("Division: ", a / b)
    

print("===== RESULTS =====")
    
# add_numbers(first_num, second_num)
# subtract_numbers(first_num, second_num)
# multiply_numbers(first_num, second_num)
# divide_numbers(first_num, second_num)

# Upgraded function and result display
def add_numbers(a, b):
    return a + b
    
def subtract_numbers(a, b):
    return a - b
    
def multiply_numbers(a, b):
    return a * b
    
def divide_numbers(a, b):
    if b==0:
        return "Cannot divide by zero"
    return a / b


print("Addition:", add_numbers(first_num, second_num))
print("Subtraction:", subtract_numbers(first_num, second_num))
print("Multiplication:", multiply_numbers(first_num, second_num))
print("Division:", divide_numbers(first_num, second_num))