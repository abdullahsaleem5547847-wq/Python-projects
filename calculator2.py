num1 = float(input("Pehla number: "))
operator = input("Operation (+, -, *, /): ")
num2 = float(input("Doosra number: "))

if operator == "+":
    print(num1 + num2)
elif operator == "-":
    print(num1 - num2)
elif operator == "*":
    print(num1 * num2)
elif operator == "/":
    if num2 != 0:
        print(num1 / num2)
    else:
        print("Zero se divide nahi kar sakte.")
else:
    print("Operation samajh nahi aayi.")