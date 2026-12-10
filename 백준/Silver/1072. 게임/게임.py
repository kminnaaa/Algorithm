X, Y = map(int, input().split())
Z = Y * 100 // X

left, right = 0, X

ans = -1
while left <= right:
    mid = (left + right) // 2
    tmp = (Y + mid) * 100 // (X + mid)

    if tmp > Z:
        ans = mid
        right = mid - 1
    else:
        left = mid + 1

print(ans)