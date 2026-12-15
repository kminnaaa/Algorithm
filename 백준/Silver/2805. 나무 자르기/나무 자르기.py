import sys
input = sys.stdin.readline

N, M = map(int, input().split())
trees = list(map(int, input().split()))

# 적어도 M미터의 나무 - 절단기에 설정할 수 있는 높이의 최댓값
right = max(trees)
left = 0

ans = 0
while left <= right:
    cnt = 0
    mid = (left + right) // 2
    for t in trees:
        if t - mid > 0:
            cnt += (t - mid)
    
    if cnt < M:
        right = mid - 1
    else:
        ans = mid
        left = mid + 1

print(ans)