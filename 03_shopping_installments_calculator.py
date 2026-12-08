items_input=input("itema_input :")
price=float(input("Total_price:"))
discount_pct=float(input("discount_pct%:"))
months=int(input("months:"))
X=[n.strip () for n in items_input. split (",")]
discount_val=price*discount_pct/100
final_price=price-discount_val
monthly_pay=final_price/months
print("_"*30)
print(f"items count: {len(X)}")
print(f"price: {price:.0f}")
print(f"discount_pct : {discount_pct:.0f}")
print(f"final_price : {final_price:.0f}%")
print(f"monthly_pay : {monthly_pay:.0f}")
print("_"*30)
for item in X:
  print (f"-{item}")
