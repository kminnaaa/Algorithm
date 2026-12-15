N = int(input())
request = list(map(int, input().split()))
M = int(input())    # 총예산

# 1. 모든 요청이 배정될 수 있는 경우 - 요청한 금액을 그대로 배정한다.
# 2. 모든 요청이 배정될 수 없는 경우 - 특정한 정수 상한액을 계산하여 그 이상인 예산요청에는 모두 상한액을 배정한다.
#    상한액 이하의 예산요청에 대해서는 요청한 금액을 그대로 배정한다.


left, right = 0, max(request)
ans = max(request)

while left <= right:
    cnt = 0
    mid = (left + right) // 2

    for b in request:
        cnt += min(b, mid)
        
    if cnt > M:
        right = mid - 1
    else:
        ans = mid
        left = mid + 1
  
print(ans)