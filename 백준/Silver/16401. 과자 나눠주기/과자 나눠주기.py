neph, snack = map(int, input().split())
length = list(map(int, input().split()))

# 최대한 긴 길이로 동일하게 나눠줘야 함
# 여러 조각 합칠 수 없고, 버리거나 나눌 수만 있음

left, right, ans = 1, max(length), 0
while left <= right:
    cnt = 0
    mid = (left + right) // 2

    for s in length:
        cnt += (s // mid)

    if cnt >= neph:
        ans = mid
        left = mid + 1
    else:
        right = mid - 1

print(ans)