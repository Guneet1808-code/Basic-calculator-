print("Welcome to the Calculator!!")
print("Please select an operation:")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Exit")
x=int(input("Enter a option:"))
y=int(input("Enter the number of values to be taken:"))

numbers = []  

for i in range(y):
    num = float(input("Enter number: "))
    numbers.append(num)

if x==1:
    result=0
    for num in numbers:
        result += num
    print(result)

elif x==2:
    result=numbers[0]
    for num in numbers:
        result -= num
    print(result)

elif x==3:
    result=numbers[0]
    for num in numbers:
        result *= num
    print(result)

elif x==4:
    result=numbers[0]
    for num in numbers:
        result /= num
    print(result)


elif x==5:
    print("Goodbye!")
    exit()

else:
    print("Invalid option!")
    exit()