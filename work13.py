#Write a program that takes a single character as input and checks whether it is:
#• A vowel
#• A consonant
#• Or not an alphabet
char = input("Enter a single character: ")
if len(char) != 1 or not char.isalpha():
    print("Input is not a single alphabet character.")
else:
    char = char.lower()
    if char in 'aeiou':
        print(char, "is a vowel.")
    else:
        print(char, "is a consonant.")  