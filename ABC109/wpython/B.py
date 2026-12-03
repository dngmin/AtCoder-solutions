N = int(input())
W_list = list()
before = False
for _ in range(N):
    W = input()
    if not before:
        W_list.append(W)
        before = W[-1]
        continue
    if before != W[0] or W in W_list:
        print("No")
        break
    W_list.append(W)
    before = W[-1]

else:
    print("Yes")