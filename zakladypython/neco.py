mix = [42, "Python", 3.14, True, None]
print(f"Mix: {mix}")
for prvek in mix:
    print(f"  {prvek!r:10} → typ: {type(prvek).__name__}")
