num_A, num_B = map(int, input().split())
A = set(map(int, input().split()))
B = set(map(int, input().split()))

s = A - B
arr = []
for e in s:
    arr.append(e)

arr.sort()
print(len(s))
if s: print(*arr)