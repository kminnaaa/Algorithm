R, C = map(int, input().split())
farm = [list(input().strip()) for _ in range(R)]

#  . 빈 칸, S 양, W 늑대
# 늑대 상하좌우 이동 가능

dx = [-1, 1, 0, 0]
dy = [0, 0, 1, -1]

# W랑 S가 처음부터 맞붙어있지만 않으면 된다 ..
for y in range(R):
    for x in range(C):
        if farm[y][x] == 'W':
            for i in range(4):
                nx = x + dx[i]
                ny = y + dy[i]

                if 0 <= nx < C and 0 <= ny < R:
                    if farm[ny][nx] == 'S':
                        print(0)
                        exit(0)
                    elif farm[ny][nx] == '.':
                        farm[ny][nx] = 'D'

print(1)
for row in farm:
    print(''.join(row))