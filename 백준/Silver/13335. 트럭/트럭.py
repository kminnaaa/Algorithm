from collections import deque

N, W, L = map(int, input().split())
weight = list(map(int, input().split()))
bridge = deque([0] * W)   # W대만큼 올라갈 수 있음 (단위 길이)

# 각 트럭: 단위시간에 단위길이(w)만큼만 이동할 수 있다고 가정
# N개 트럭, 최대하중 L
# N개의 무게들
time = 0
while bridge:
    time += 1
    bridge.popleft()
    # 다리에 올라갈 수 있으면 올리고
    # 올라갈 수 있는 조건 -> 1. 현재 다리 위 무게 합 + weight[0] <= L
    if weight:
        if sum(bridge) + weight[0] <= L:
            bridge.append(weight[0])
            weight.pop(0)
    # 올라갈 수 없으면, 다리 위에 있는 거만 이동시켜 -> append(0)
        else:
            bridge.append(0)

print(time)