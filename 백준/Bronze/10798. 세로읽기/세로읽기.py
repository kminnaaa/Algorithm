orders = [list(input().strip()) for _ in range(5)]

leng = []
for n in range(5):
    leng.append(len(orders[n]))

for x in range(max(leng)):
    for y in range(5):
        if x < leng[y]:
            print(orders[y][x], end='')