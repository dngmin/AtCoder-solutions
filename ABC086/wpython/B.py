a, b = input().split()
ab = int(a + b)
i = 1
while i*i <= ab:
    if ab == i*i:
        print("Yes")
        break
    i+=1
else:
    print("No")