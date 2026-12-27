N = int(input())
A_list = list(map(int,input().split()))
B_list = list(map(int,input().split()))
maximum = list()
for i in range(N):
    B_arrange = B_list[i:] + B_list[:i]
    count = 0
    for j in range(N):
        count += 1 if A_list[j] == B_arrange[j] else 0
    maximum.append(count)
print(max(maximum))