purchase=int(input("enter how much you purchased :"))
if purchase>=10000:
    final_price1=purchase*0.85
    print("the person is shoped more than 10000 so he will get 15% discount",final_price1)
elif purchase>=100000:
    final_price2=purchase*0.80
    after_GST=final_price2*1.18
    print("the person is premium member so he/she get extra 5% discunt after adding 18% GST total price is",after_GST)