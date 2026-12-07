from itertools import combinations

N, M = map(int, input().split())
lab_map = [list(map(int, input().split())) for _ in range(N)]

dx = [0, 0, -1, 1]
dy = [-1, 1, 0, 0]

def dfs(y, x):
    if 0 <= y < N and 0 <= x < M:
        if visited[y][x] == 0:
            visited[y][x] = 1

            for i in range(4):
                ny = y + dy[i]
                nx = x + dx[i]

                if 0 <= ny < N and 0 <= nx < M and lab_map[ny][nx] == 0:
                    dfs(ny, nx)

# 1. 아무 0 3개에다 벽 세워보고,
# 2. 매번 안전영역 구해보고 (1 만나기 전까지 방문 -> 0 개수 세기)
# 3. 그중 최댓값

# 1. 벽 세울 3곳 어케 찾을거?? - combinations
space = []
viruses = []
for y in range(N):
    for x in range(M):
        if lab_map[y][x] == 0:
            space.append([y, x])
        elif lab_map[y][x] == 2:
            viruses.append([y, x])

ans = 0
# com : ([0, 1], [0, 2], [0, 3])
for com in combinations(space, 3):
    tmp = 0
    visited = [[0] * M for _ in range(N)]

    # 벽 세우기
    for y, x in com:
        lab_map[y][x] = 1
    
    # 바이러스 확산 : 방문 = 감염
    for y, x in viruses:
        dfs(y, x)
    
    for y in range(N):
        for x in range(M):
            if lab_map[y][x] == 0 and not visited[y][x]:
                tmp += 1

    # 원상복구
    for y, x in com:
        lab_map[y][x] = 0

    ans = max(ans, tmp)

print(ans)