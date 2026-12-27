# LESSON 06: PYTHON FUNCTIONS

# Example 1: Simple function
def welcome():
    print("Welcome to Python Functions!")
    
    
# Example 2: Function with a parameter
def greet(name):
    print("Hello,", name)
    
    
# Example 3: Function with two parameters
def add_numbers(a,b):
    result = a + b
    print("Addition:", result)
    
    
# Example 4: Function with return
def multiply_numbers(a,b):
    return a * b


# Calling the functions
welcome()

greet("Abdullah")

add_numbers(10, 5)

answer = multiply_numbers(4, 5)
print("Multiplication:", answer)