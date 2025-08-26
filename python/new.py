print("hehho world")
# This is a simple Python script that swaps two numbers using a function.
x = int(input("Enter the first number: "))
y = int(input("Enter the second number: "))

def swap_numbers(a, b):
    temp = a
    a = b
    b = temp
    print("Given numbers are:")
    print("x:", a)
    print("y:", b)

swap_numbers(x, y)
print("After swapping the numbers:")
print("x:", y)
print("y:", x)


    