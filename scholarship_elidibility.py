avg=int(input("enter average :"))
atten=int(input("enter attendance :"))
income=int(input("enter family income :"))
if avg>=95:
    print("50,000")
elif (90>=avg<=94):
    print("30,000")
elif (85>=avg<=89):
    print("20,000")
else:
    print("not eligible for scholarship")

