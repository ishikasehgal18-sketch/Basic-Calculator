# 2.  BASIC CALCULATOR using if-else statements
num1=int(input("Enter the number:"))
num2=int(input("Enter the number:"))
operations= input("Enter the operation you want to perform (+, -, *, /):")
if operations == "+":
     print("the result is:",num1 +num2 )
elif operations == "-":
     print("the result is:",num1 - num2)
elif operations == "*":
     print("the result is:",num1 * num2)
elif operations == "/":
     if num2 ==0:
          print("error: division by zero is not allowed")
     else:
          print("the result is:",num1 / num2)
else:
     print("Invalid operation")