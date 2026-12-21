N, M, X = map(int,input().split())
A_list = [0]*(N+1)
for A in list(map(int,input().split())):
    A_list[A] = 1
print(min(A_list[:X].count(1), A_list[X:].count(1)))