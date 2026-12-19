import heapq

N = int(input())

ans = []
for i in range(N):
    row = list(map(int, input().split()))

    for num in row:
        heapq.heappush(ans, num)

        if len(ans) > N:
            heapq.heappop(ans)

print(ans[0])
