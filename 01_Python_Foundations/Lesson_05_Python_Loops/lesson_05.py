# LESSON 05: PYTHON LOOPS

print("===== FOR LOOP =====")

for number in range(1, 11):
    print(number)
    
    
print("===== WHILE LOOP =====")

count = 1

while count <= 5:
    print(count)
    count += 1
    
    
print("===== BREAK EXAMPLE =====")

for number in range(1, 6):
    if number == 4:
        break
    
    print(number)
    
    
print("===== CONTINUE EXAMPLE =====")

for number in range(1, 6):
    if number == 3:
        continue
    
    print(number)