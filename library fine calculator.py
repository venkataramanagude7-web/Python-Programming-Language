n=int(input("enter n value :"))
if n<=5:
    fine=n*2
    print(f"total cost for {n} days is {fine}")
elif 5<n<=10:
    fine=n*5
    print(f"total cost for {n} days is {fine}")
elif 10<n<=20:
    fine=n*10
    print(f"total cost for {n} days is {fine}")
elif 20<n<=50:
    fine=n*10
    print(f"total cost for {n} days is {fine}")
elif n>50:
    print("membership is suspended")