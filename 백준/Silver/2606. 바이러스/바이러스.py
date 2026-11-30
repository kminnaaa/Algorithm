C = int(input())
pair = int(input())
network = [[] for _ in range(C + 1)]

visited = [False] * (C + 1)

def dfs(n):
    visited[n] = True

    for com in network[n]:
        if not visited[com]:
            dfs(com)

# 인접리스트 : 인덱스 = 각 컴퓨터, 요소 = 연결 컴퓨터
for i in range(pair):
    x, y = map(int, input().split())
    network[x].append(y)
    network[y].append(x)

# 1번 컴퓨터 감염
dfs(1)

# 답 = 1번이 감염시킨 컴퓨터 수 = 방문배열 2번부터 탐색
ans = 0
for t in range(2, C + 1):
    if visited[t] == True:
        ans += 1

print(ans)