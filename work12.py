#Write a program that takes the purchase amount and applies discount:
#• Above 5000 → 20% discount
#• 2000–5000 → 10% discount
#• Below 2000 → No discount
amount = float(input("Enter the purchase amount: "))
if amount > 5000:
    discount = 0.20 * amount    
elif amount >= 2000:
    discount = 0.10 * amount
else:
    discount = 0.0
final_amount = amount - discount
print("The final amount after discount is:", final_amount)