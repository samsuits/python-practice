# problem statement:
#ask for two numbers. Print their sum, difference, product and division.
#If the second number is 0, print a message instead of dividing.

first = float(input("First: "))
second = float(input("Second: "))

print("Sum: ", first + second)
print("Difference: ", first - second)
print("Product: ", first + second)

if second == 0:
    print("Cannot divide by zero.")
else:
    print("Division: ", first / second)


