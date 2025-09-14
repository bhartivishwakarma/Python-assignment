#Write a program that prints the absolute value of a given number (without using Python’s abs()function).
num = float(input("Enter a number: "))
if num >= 0:
    print("The absolute value of", num, "is:", num)
else:
    print("The absolute value of", num, "is:", -num)    