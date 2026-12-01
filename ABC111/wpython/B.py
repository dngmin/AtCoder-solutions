N = int(input())
for i in range(0,9):
    if i * 111 < N <= (i+1) * 111:
        print((i+1) * 111)
        break