gst=0.18
price=[100,200,350,700,560]
new_price=[]
 # for x in price:
 #   newprice.append((gst*x)+x)
 # rint(newprice)
new_price=map(lambda x:(x*gst)+x,price)
print(list(new_price))
