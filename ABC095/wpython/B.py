N, X = map(int,input().split())
m_list = list()
for _ in range(N):
    m = int(input())
    m_list.append(m)
    X -= m
print(N + X//min(m_list))