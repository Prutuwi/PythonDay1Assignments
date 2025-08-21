num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

operation = input("Enter the operation ( A or a for Addition, S or s for Subtraction, M or m for Multiplication, D or d for Division): ")

def add(num1, num2):
     return num1 + num2

def sub(num1, num2):
     return num1 - num2

def mul(num1, num2):
     return num1 * num2

def div(num1, num2):
     return num1 / num2


if operation == "a" or operation == "A":
    result = add(num1, num2)
    print(result)

elif operation == "s" or operation == "S":
     result = sub(num1, num2)
     print(result)

elif operation == "m" or operation == "M":
      result = mul(num1, num2)
      print(result)

elif operation == "d" or operation == "D":
      result = div(num1, num2)
      print(result)

else:
     print("Invalid operation")