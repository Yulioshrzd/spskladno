for kamarad in ["Adam", "Bert", "Cyril", "Dan"]:
    print("Můj kamarád je:", kamarad)
    if kamarad == "Bert":
        break  # po Bertovi končíme
print("Konec")

i = 0
while i < 10:
    i += 1
    if i % 2 == 0:
        continue  # sudá čísla přeskočíme
    print(f"  Liché: {i}")
print("Hotovo")
