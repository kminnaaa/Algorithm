K, N = map(int, input().split())
lines = [int(input()) for _ in range(K)] # K개의 랜선 길이들

# 길이가 같은 N개 이상의 랜선으로 만들어야 함
# 최대 길이

left, right = 1, max(lines)
ans = 0
while left <= right:
    cnt = 0
    mid = (left + right) // 2

    for l in lines:
        cnt += (l // mid)
    
    if cnt < N:
        right = mid - 1
    else:
        ans = mid
        left = mid + 1

print(ans)