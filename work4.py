#Write a program that takes two numbers from the user and swaps them, then prints before and after swapping.
a = input("Enter first number: ")
b = input("Enter second number: ")
print("Before swapping: a =", a, ", b =", b)
a, b = b, a
print("After swapping: a =", a, ", b =", b)