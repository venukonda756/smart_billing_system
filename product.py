products={"apple":50,"milk":30,
          "bread":40,"eggs":60,
          "rice":70}

user_input=input("Enter items:")

items=user_input.split(",")
clean_items=[]
invalid=[]

for item in items:
    clean_items.append(item.strip().lower())
unique_items=[]
for item in clean_items:
    if item not in unique_items:
        unique_items.append(item)   # ✅ THIS LINE MISSING

cart ={}


for item in unique_items:
    if item in products:
        qty=int(input(f"How many {item.title()} do you want? "))
        cart[item]=qty
    else:
         invalid.append(item)
  


total=0
print("\n--------INVOICE--------\n")
for item, qty in cart.items():
    
    price=products.get(item)
    item_total=qty*price
    total+=item_total

    print(f"{item.title()}*{qty}: ₹{item_total}")
print("----------------------\n")
print(f"Total : ₹{total}")
print("----------------------\n")

if invalid:
    print('Unavailable Items:')
    print(",".join([i.title() for i in invalid]))

