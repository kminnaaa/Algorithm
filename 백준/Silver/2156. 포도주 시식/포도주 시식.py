glasses = int(input())
amount = [0] + [int(input()) for _ in range(glasses)]

dp = [0] * (glasses + 1)

# 잔을 선택하면 그 잔에 들어있는 포도주는 모두 마셔야 하고, 마신 후에는 원래 위치에 다시 놓아야 한다.
# 연속으로 놓여 있는 3잔을 모두 마실 수는 없다. = 연속 2잔까지 가능

# 6, 10, 13, 9, 8, 1 
# 첫 번째, 두 번째, 네 번째, 다섯 번째 포도주 잔을 선택하면 총 포도주 양이 33으로 최대

# dp[1] = 6
# dp[2] = 6 + 10
# dp[3] = 10 + 13
# dp[4] = 6 + 10 + 9
# dp[5] = 6 + 10 + 9 + 8

# dp[5] = dp[4] / dp[3] + 8 / d[2] + 8 + 9

dp[0] = 0
dp[1] = amount[1]

if glasses >= 2:
    dp[2] = amount[1] + amount[2]

    for i in range(3, glasses + 1):
        dp[i] = max(dp[i - 1], dp[i - 2] + amount[i], dp[i - 3] + amount[i - 1] + amount[i])

print(dp[glasses])