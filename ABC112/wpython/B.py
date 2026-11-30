N, T = map(int,input().split())
lowest_cost = False
for _ in range(N):
    c, t = map(int,input().split())
    if t <= T:
        lowest_cost = c if not lowest_cost else min(lowest_cost, c)
print(lowest_cost if lowest_cost else "TLE")