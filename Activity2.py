def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    return a/b
print("Select Any Operation")
print("A.Addition")
print("B.Subtract")
print("C.Multiply")
print("D.Division")
choise = input("A/B/C/D: ")
num1 = int(input("Enter First Number: "))
num2 = int(input("Enter Second Number: "))
if choise == ("A"):
    print(add(num1,num2))
elif choise == ("B"):
    print(subtract(num1,num2))
elif choise == ("C"):
    print(multiply(num1,num2))
elif choise == ("D"):
    print(divide(num1,num2))
else:
    print("Invalid Number")