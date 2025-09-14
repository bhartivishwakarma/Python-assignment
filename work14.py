#Write a program that takes 5 subject marks, calculates the average, and prints Pass if average ≥ 40, otherwise Fail.
subject1 = float(input("Enter marks for subject 1: "))
subject2 = float(input("Enter marks for subject 2: "))
subject3 = float(input("Enter marks for subject 3: "))
subject4 = float(input("Enter marks for subject 4: "))
subject5 = float(input("Enter marks for subject 5: "))
marks =subject1+subject2+subject3+subject4+subject5
average = marks / 5
if average >= 40:
    print("Pass")
else:
    print("Fail")   