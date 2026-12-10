x = 1
while True:
    if x % 3 == 0:
        print("Fizz")
        x += 1
        continue
    elif x % 7 == 0:
        print(f"Stop na cisle {x}")
        break
print(x)
x += 1
