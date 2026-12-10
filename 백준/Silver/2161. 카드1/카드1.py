from collections import deque

N = int(input())
out = []
ans = 0

cards = deque()

for i in range(1, N + 1):
    cards.append(i)

# index 0 = 제일 위, index N - 1 = 제일 아래

while len(cards) > 1:
    # 제일 위에 있느 카드를 바닥에 버린다
    out.append(cards[0])
    cards.popleft()

    # 제일 위에 있는 카드를 제일 아래 카드 밑으로 옮긴다
    cards.append(cards[0])
    cards.popleft()

ans = cards[0]

out.append(ans)

print(*out)