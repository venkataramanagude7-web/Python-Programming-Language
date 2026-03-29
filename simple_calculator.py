a=int(input("enter a value :"))
b=int(input("enter b value :"))
op=input("enter operator :")
if op=="+":
    print("addition :",a+b)
elif op=="-":
    print("subtraction :",a-b)
elif op=="*":
    print("multipucation :",a*b)
elif op=="/":
    if b!=0:
        print("division :",a/b)
    else:
        print("division not possible")
elif op=="//":
    print("floor division :",a//b)
else:
    print("Invailed Operator !")