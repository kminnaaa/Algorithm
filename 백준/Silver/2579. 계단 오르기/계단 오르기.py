stairs = int(input())
scores = [0] + [int(input()) for _ in range(stairs)]
dp = [0] * (stairs + 1)

# 계단은 한 번에 한 계단씩 또는 두 계단씩 오를 수 있다. 즉, 한 계단을 밟으면서 이어서 다음 계단이나, 다음 다음 계단으로 오를 수 있다.
# 연속된 세 개의 계단을 모두 밟아서는 안 된다.
# 단, 시작점은 계단에 포함되지 않는다. = scores[0] = 0

# 마지막 도착 계단은 반드시 밟아야 한다.

# 6 10 20 15 25 10 20
# 첫 번째, 두 번째, 네 번째, 여섯 번째 계단을 밟아 도착점에 도달하면 총 점수는 10 + 20 + 25 + 20 = 75점이 된다.

# dp[0] = 0
# dp[1] = 6 = scores[1]
# dp[2] = 16 = scores[1] + scores[2]
# dp[3] = max(dp[2], dp[1] + scores[3], dp[0] + scores[2] + scores[3])

# ... dp[7] = max(dp[5] + scores[7], dp[4] scores[6] + scores[7])

# 계단의 개수는 300이하의 자연수.. 1 ~ 300 -> 2인 경우 분기해줘야 함

dp[0] = 0
dp[1] = scores[1]

if stairs >= 2:
    dp[2] = scores[1] + scores[2]

    for i in range(3, stairs + 1):
        dp[i] = max(dp[i - 2] + scores[i], dp[i - 3] + scores[i - 1] + scores[i])

print(dp[stairs])