rent=float(input("total_rent:"))
utilities=float(input("utilities% :"))
names=input("names(use commas):")
roommates=[n.strip() for n in names. split(",")]
total=rent + utilities
share =total/len(roommates)
print("_" * 30)
print(f"rent: {rent:.0f}")
print(f"utilities: { utilities:.0f}")
print(f"total :{total:.0f}")
print(f" roommates : {len(roommates):.0f}")
print("_" * 30)
for person in roommates:
  print (f"{person:<8} pays {share:,.2f}")
