# main.py
from add import add
from sub import sub

print("Simple Calculator")

print("Choose operation:")
print("1. Add")
print("2. Subtract")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if choice == '1':
    print(add(a, b))
elif choice == '2':
    print(sub(a, b))
else:
    print("wrong choice")