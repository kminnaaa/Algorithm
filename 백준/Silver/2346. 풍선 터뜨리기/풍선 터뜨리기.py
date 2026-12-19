N = int(input())
balloons = list(enumerate(map(int, input().split()), start=1))

# 몇 번 풍선인지 들어감
answers = []
index = 0

while balloons:
    num, jump = balloons.pop(index)
    answers.append(num)

    if not balloons:
        break

    if jump > 0:
        index += jump - 1
    else:
        index += jump
    
    index = index % len(balloons)

print(*answers)