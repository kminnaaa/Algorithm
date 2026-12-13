from math import factorial

T = int(input())

for tc in range(T):
    N, M = map(int, input().split())

    # 서쪽에는 N개의 사이트가 있고 동쪽에는 M개의 사이트가 있다. (0 < N ≤ M < 30)
    west = [i for i in range(N, 0, -1)]
    east = [i for i in range(M, 0, -1)]

    # 다리를 최대한 많이 지으려고 하기 때문에 서쪽의 사이트 개수만큼 (N개) 다리를 지으려고 한다.

    # 다리끼리는 서로 겹쳐질 수 없다 = 서쪽 숫자가 동쪽 숫자보다 작거나 같아야 함
    # mCn?? combinations
    ans = factorial(M) // (factorial(N) * factorial(M - N))

    print(ans)