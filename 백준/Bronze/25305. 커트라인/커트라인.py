N, k = map(int, input().split())
score = list(map(int, input().split()))
score.sort(reverse=True)

prize = []
for i in range(k):
    prize.append(score[i])

prize.sort()
print(prize[0])