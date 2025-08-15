print("Welcome to the calculator")
number_one = int(input("enter the first number"))
number_two = int(input("enter the second number"))
print("enter1-Add\nenter2-Substract\nenter3-multiplication\nenter4-Divion")
operation = int(input("enter your choice:"))
if operation==1:
    value =number_one + number_two
elif operation==2:
    value =number_one - number_two
elif operation==3:
    value = number_one * number_two
elif operation==4:
    if number_two != 0:
        value = number_one / number_two
    else:
        value = "Error: Division by zero"
else:
    print("invalid")
print(value)

