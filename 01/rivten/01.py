f = open("input.txt")
dial = 50
res = 0
for l in f.readlines():
    op, count =  l[0], int(l[1:].strip())
    if op == "L":
        dial -= count
    else:
        dial += count
    dial %= 100
    if dial == 0:
        res += 1
f.close()
print(res)
