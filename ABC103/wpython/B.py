S = input()
T = input()
for i in range(len(S)):
    S = S[1:] + S[0]
    if S == T:
        print("Yes")
        break
else:
    print("No")