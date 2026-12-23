N = int(input())
D, X = map(int,input().split())
chocolate = X
for i in range(N):
    A = int(input())
    count = 0
    d = 1
    while d <= D:
        d += A
        count += 1
    chocolate += count
print(chocolate)