N = int(input())
s_list = list()
s_set = set()
for _ in range(N):
    s = input()
    s_list.append(s)
    s_set.add(s)
M = int(input())
t_list = list()
for _ in range(M):
    t = input()
    t_list.append(t)
output = 0
for s in s_set:
    output = max(output, s_list.count(s) - t_list.count(s))
print(output)