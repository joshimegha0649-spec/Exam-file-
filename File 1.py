print("Welcome tot the Bill splitter App!")
print()

billamount = float(input("Enter total bill amount:"))
numberofpeople = int(input("Enter number of people:"))
tippercentage = int(input("Enter tip percentage(0/5/10/15/20):"))
print()

Tipamount = billamount * tippercentage / 100
Finalbill = billamount + Tipamount
perperson = Finalbill / numberofpeople

print("Tip Amount: ₹",Tipamount)
print("Final bill(with tip): ₹", Finalbill)
print("Each person shuld pay: ₹",perperson)
print() 

more = input("Would you like to calculate another bill? (y/n):")
print("...")



