import sys
from collections import deque

input = sys.stdin.readline

left = list(input().strip())
right = deque()
M = int(input())
commands = [list(input().split()) for _ in range(M)]

# 명령어가 수행되기 전에 커서는 문장의 맨 뒤에 위치하고 있다
for cmd in commands:
    if len(cmd) == 1:
        # L: 커서를 왼쪽으로 한 칸 옮김 (커서가 문장의 맨 앞이면 무시됨)
        if cmd[0] == 'L':
            if left:
                right.appendleft(left.pop())
        # D: 커서를 오른쪽으로 한 칸 옮김 (커서가 문장의 맨 뒤이면 무시됨)
        elif cmd[0] == 'D':
            if right:
                left.append(right.popleft())
        # B: 커서 왼쪽에 있는 문자를 삭제함 (커서가 문장의 맨 앞이면 무시됨)
        elif cmd[0] == 'B':
            # 삭제로 인해 커서는 한 칸 왼쪽으로 이동한 것처럼 나타나지만, 실제로 커서의 오른쪽에 있던 문자는 그대로
            if left:
                left.pop()
    # P $:	$라는 문자를 커서 왼쪽에 추가함
    else:
        left.append(cmd[1])
        

print(''.join(left) + ''.join(right)) 
