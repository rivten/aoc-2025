f = open("input.txt")
dial = 50
click = 0
for l in f.readlines():
    op, count =  l[0], int(l[1:].strip())
    mult = 1 if op == "L" else -1
    for _ in range(count): # blurgh :(
        dial += mult
        dial %= 100
        if dial == 0:
            click += 1
f.close()
print(click)
