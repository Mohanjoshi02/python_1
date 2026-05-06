a = []
price = []
total = 0
while True:
    i = input("Enter any fruit name ")  
    if i == "done":
        break
    else:
        a.append(i)
        c = float(input(f"Enter price of {i}:$"))
        price.append(c)
print("------YOUR CART------")
for fruit in a:
    print(fruit)
print()    
for amount in price:
    total += amount
print(f"Your total is {total}")