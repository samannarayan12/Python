import random

rice = 45 * 3
sugar = 40 * 2.5
oil = 130 * 1.8
bill = float(rice + sugar + oil)
delivery = random.randint(5, 10)

print("Rice:", rice, "\nSugar:", sugar, "\nOil:", oil)
print("Total bill (integer):", int(bill))
print("Total bill (string):", str(bill))
print("Delivery charge:", delivery)
print("Final bill:", int(bill + delivery))