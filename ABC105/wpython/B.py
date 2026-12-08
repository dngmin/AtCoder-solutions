N = int(input())
while N >= 0:
    if N % 7 == 0:
        print("Yes")
        break
    N -= 4
else:
    print("No")