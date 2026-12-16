N = int(input())
S = input()
maximum = 0
for i in range(N):
    front = set()
    back = set()
    for s in S[:i]:
        front.add(s)
    for s in S[i:]:
        back.add(s)
    maximum = max(maximum, len(front&back))
print(maximum)