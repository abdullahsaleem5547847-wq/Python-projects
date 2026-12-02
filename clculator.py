num=78
num2=8
operator=input("enter your operator: ")
if operator=="+":
    print(num+num2)
elif operator=="-":
    print(num-num2)
elif operator=="*":
    print(num*num2)
elif operator=="/":
    print(num/num2)
elif operator=="**":
    print(num**num2)
elif operator=="//":
    print(num//num2)
elif operator=="%":
    print(num%num2)        
else:
    print("enter valed operator")