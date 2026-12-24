A, B = map(int,input().split())
count = 0
for i in range(A,B+1):
    if str(i)[:2] == str(i)[3:][::-1]:
        count += 1
print(count)