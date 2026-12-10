class insufficientBalance(Exception):       #we can also create exception by function(def)
    pass

balance = 2000
try:
    amount = float(input("Enter Balance to withdraw: "))
    if amount>balance:
        raise insufficientBalance("Insufficient Balance!")
    else:
        print("Withdrawn Successfully!")
        print("Current Balance:", balance-amount)

except insufficientBalance as e:
    print(e)