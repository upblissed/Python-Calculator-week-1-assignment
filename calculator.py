num1_str = input("Enter first number: ")
num1 = float(num1_str)

num2_str = input("Enter second number: ")
num2 = float(num2_str)

operation = input("Enter operation (+, -, *, /): ")

result = None

if operation == '+':
    result = num1 + num2
elif operation == '-':
    result = num1 - num2
elif operation == '*':
    result = num1 * num2
elif operation == '/':
    if num2 == 0:
      print("Error: Cannot divide by zero.")
    else:
        result = num1 / num2
else:
    print("Error: Invalid operation! Please use +, -, *, or /.")

if result is not None:
    display_num1 = int(num1) if num1 == int(num1) else num1
    display_num2 = int(num2) if num2 == int(num2) else num2
    display_result = int(result) if result == int(result) else result
    print(f"{display_num1} {operation} {display_num2} = {display_result}")