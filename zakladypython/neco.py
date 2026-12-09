x = 0  # tento řádek neměňte
while True:  # tento řádek neměňte
# Váš kód sem 👇
    x += 1
    if x > 20:
        break
    if x < 2 or x % 2 != 0:
        continue
    print(x)
print("Hotovo")