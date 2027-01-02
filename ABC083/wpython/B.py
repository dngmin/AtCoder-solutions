N, A, B = map(int,input().split())
total = 0
for i in range(1,N+1):
    demical_sum = 0
    ori = i
    while i != 0:
        demical_sum += i%10
        i //= 10
    if A <= demical_sum <= B:
        total += ori
print(total)