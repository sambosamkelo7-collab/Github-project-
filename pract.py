num1 = int(input("enter your number: "))
num2 = int(input("enter your number: "))
sign = input("enter your sign (+,-,*,/): ")

result = 0
if sign == "+":
        result = num1 + num2
    
    
elif sign == "-":
        result = num1 - num2

elif sign == "*":
        result = num1 * num2

elif sign == "/":
        result = num1 / num2
print(result)

    