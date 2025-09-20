def add(num1,num2):
    return num1+num2
def sub(num1,num2):
    return num1-num2
def mul(num1,num2):
    return num1*num2
def div(num1,num2):
    return num1/num2
print("Please select the operation")
print("1.Add")
print("2.Subtract")
print("3.Multiply")
print("4.Divide")
choice = int(input("Enter choice(1/2/3/4):"))
num1 = int(input("Enter first number:"))
num2 = int(input("Enter second number:"))
if choice == 1:
    print(add(num1,num2))
elif choice == 2:
    print(sub(num1,num2))
elif choice == 3:   
    print(mul(num1,num2))
elif choice == 4:
    print(div(num1,num2))
else:
    print("Invalid input")