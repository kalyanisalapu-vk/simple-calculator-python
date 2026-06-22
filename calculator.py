print("=== Simple Calculator === ")
num1 = int(input("enter first number :"))
num2 = int(input("enter second number :"))
print("1.Addition \n2.Subtraction \n3.Multiplication \n4.Division")
choice = int(input("Choose one option : "))
if choice == 1:
    print(f"addition:{num1+num2}")
elif choice == 2:
    print(f"subtraction:{num1-num2}")
elif choice == 3:
    print(f"Multiplication : {num1*num2}")
elif choice == 4:
    if num2 == 0:
        print("Cannot divide by zero")
    else:
        print(f"division:{num1/num2}")
else :
    print("Invalid choice! Please choose between 1 - 4")
