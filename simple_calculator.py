#Simple calculator in python

print("=== Simple Calculator ===")

#Take input from the user

num1 = float(input("Enter the first number: "))

num2 = float(input("Enter the second number: "))

#Choose Operation

print("Choose Operation:")

print("1. Add")

print("2. Substract")

print("3. Multiply")

print("4. Devide")

choice = input("Enter your choice(1/2/3/4): ")

#Perform Operation

if choice == "1":

  result = num1 + num2

  print(f"\nResult: {num1} + {num2} = {result}")

elif choice == "2":

  result = num1 - num2

  print(f"\nResult: {num1} - {num2} = {result}")

elif choice == "3":

  result = num1 * num2

  print(f"\nResult: {num1} * {num2} = {result}")

elif choice == "4":

  result = num1 / num2

  print(f"\nResult: {num1} / {num2} = {result}")

else:

  print("Invalid choice! Please enter 1, 2, 3 or 4")