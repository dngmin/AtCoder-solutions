A, B = map(int,input().split())
if B >= 2*A: print(-1)
else:
    count = 0
    while A*2  > (2*A - B) * 2**count:
        count += 1
    print(count)