#Write a program that asks the user to enter a number and prints whether it is positive, negative,or zero.
num = float(input("Enter a number: "))
if num > 0:
    print(num, "is a positive number.")
elif num < 0:
    print(num, "is a negative number.")
else:
    print("The number is zero.")    
    