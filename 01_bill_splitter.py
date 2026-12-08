bill=float(input("Total bill(Rs):")) 
tip_pct=float(input ("Tip%:"))
names= input ("Names(use commas):")
people =[n.strip() for n in names. split(",")]
tip=bill*tip_pct/100
total = bill+tip 
share =total/len(people)
print ("_"*40)
print (f"bill      :Rs ({bill:.2f}")
print (f"Tip ({tip_pct:.0f}%): Rs {tip:,.0f}")
print (f"Grand total :Rs ({total:.0f}")
print (f"people : {len(people)}")
print ("_"*30)
for person in people :
  print (f"({person:<8} pays Rs ({share:,.2f}")
