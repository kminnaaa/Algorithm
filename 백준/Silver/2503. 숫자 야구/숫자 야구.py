from itertools import permutations

N = int(input())
questions = [list(map(int, input().split())) for _ in range(N)]

# [..][0] = 세자리수, [..][1] = 스트라이크, [..][2] = 볼
# 위치, 숫자 다 같으면 스트라이크
# 숫자 있고 위치 다르면 볼

n = [1, 2, 3, 4, 5, 6, 7, 8, 9]

cnt = 0
for num in permutations(n, 3):
    flag = 0
    # 한 추측쌍
    for q in questions:
        guess, strike, ball = q
        guess_list = list(map(int, str(guess)))
        
        # 한 추측쌍 - 한 숫자에 대해 검사
        strike_cnt, ball_cnt = 0, 0
        for i in range(3):
            if guess_list[i] in num:
                if guess_list[i] == num[i]:
                    strike_cnt += 1
                else:
                    ball_cnt += 1
        
        if not (strike_cnt == strike and ball_cnt == ball):
            flag = 0
            break
        else:
            flag = 1

    if flag == 1:
        cnt += 1

print(cnt)
