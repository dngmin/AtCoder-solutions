N, M = map(int,input().split())
A_list = list(map(int,input().split()))
on_field = [False] * 101
for A in A_list:
    on_field[A] = True
for _ in range(M):
    X, Y = map(int,input().split())
    on_field[X], on_field[Y] = False, True
for i in range(101):
    if on_field[i]:
        print(i, end = " ")