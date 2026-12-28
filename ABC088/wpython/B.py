N = int(input())
a_list = list(map(int,input().split()))
a_list.sort(reverse=True)
A = 0
B = 0
for i, a in enumerate(a_list):
    if i%2 == 0: A += a
    else: B += a
print(A-B)