#Write a program that takes marks as input and prints the grade:
#• 90 and above → A
#• 75 to 89 → B
#• 50 to 74 → C
#• Below 50 → Fail
marks = float(input("Enter your marks: "))
if marks >= 90:
    grade = 'A'
elif marks >= 75:
    grade = 'B' 
elif marks >= 50:
    grade = 'C'
else:
    grade = 'Fail'
print("Your grade is:", grade) 