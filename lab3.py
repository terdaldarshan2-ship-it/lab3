amount = float(input("Enter purchase amount: "))

if amount < 2000:
    discount = amount * 0.05
elif amount <= 5000:
    discount = amount * 0.10
else:
    discount = amount * 0.15

final_amount = amount - discount

print("Purchase Amount:", amount)
print("Discount:", discount)
print("Final Amount:", final_amount)

final_amount = amount - discount

gst = final_amount * 0.05

total = final_amount + gst

print("Discount:", discount)
print("GST:", gst)
print("Final Amount:", total)