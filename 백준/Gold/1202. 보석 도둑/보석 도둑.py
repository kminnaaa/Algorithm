import heapq
import sys

input = sys.stdin.readline

N, K = map(int, input().split())
gems = [list(map(int, input().split())) for _ in range(N)]
weights = [int(input()) for _ in range(K)]

# 보석이 총 N개 있다. 각 보석은 무게 Mi와 가격 Vi를 가지고 있다. [[무게, 가격], [무게, 가격], ...]
# 상덕이는 가방을 K개 가지고 있고, 각 가방에 담을 수 있는 최대 무게는 Ci이다. 가방에는 최대 한 개의 보석만 넣을 수 있다.

gems.sort()
weights.sort()

options = []
heapq.heapify(options)
ans = 0
idx = 0
for bag in weights:
    for i in range(idx, N):
        if gems[i][0] <= bag:
            heapq.heappush(options, -gems[i][1])
            idx += 1
        else:
            break
        
    if options:
        ans += -heapq.heappop(options)

print(abs(ans))