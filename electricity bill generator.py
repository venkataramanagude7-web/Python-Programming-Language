units=int(input("enter number of units consumed :"))
if units<=100:
    bill=units*5
    print(f"total bill for {units} is {bill}")
elif 100<units<=200:
    bill=units*8
    print(f"total bill for {units} is {bill}")
elif 200<units<=400:
    bill=units*10
    print(f"total bill for {units} is {bill}")
elif units>500:
    bill=units*10
    print(f"total bill for {units} is {bill}")
    surcharge=bill/10
    total=bill+surcharge
    print("The bill is greater than 5000 so it get 10% surcharge")
    print(f"so the total bill is {total}")