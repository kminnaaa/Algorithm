N, M, K = map(int, input().split())
board = [[0] * M for _ in range(N)]

for _ in range(K):
    R, C = map(int, input().split())
    sticker = [list(map(int, input().split())) for _ in range(R)]

    occupied = False

    # 붙일 수 있는지 없는지 검사
    # 안 겹치나 검사하고
    # 안 겹치면 붙이기
    # 겹치면 회전
    for _ in range(4):
        for y in range(N - R + 1):
            for x in range(M - C + 1):

                flag_possible = True

                # 이미 있는지
                for i in range(R):
                    for j in range(C):
                        if sticker[i][j] == 1 and board[y+i][x+j] == 1:
                            flag_possible = False
                            break

                    if not flag_possible:
                        break

                # 없는 경우
                if flag_possible:
                    for k in range(R):
                        for l in range(C):
                            if sticker[k][l] == 1:
                                board[y+k][x+l] = 1

                    occupied = True
                    break

            if occupied:
                break

        if occupied:
            break

        # 못 붙인 경우 - 회전
        rotated = []

        for i in range(C):
            tmp = []
            for j in range(R-1, -1, -1):
                tmp.append(sticker[j][i])
            
            rotated.append(tmp)
        
        sticker = rotated
        R, C = C, R

        

ans = 0
for i in range(N):
    for j in range(M):
        if board[i][j] == 1:
            ans += 1

print(ans)