# this is test edit
#ask the user for two numbers
#we use float to allow for decimal numbers
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

#perform the four basic math operations
addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2

#check if the second number is zero before dividing to avoid an error
if num2 != 0:
    division = num1 / num2
    print("Division:", division)
else:
    print("Division: Cannot divide by zero.")

#display the results
print("Addition:", addition)
print("Subtraction:", subtraction)
print("Multiplication:", multiplication)
