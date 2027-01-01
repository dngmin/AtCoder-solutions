A, B = map(int,input().split())
S = input()
for i in range(A+B+1):
    if i == A:
        if S[i] != '-':
            print("No")
            break
    else:
        if not(ord('0') <= ord(S[i]) <= ord('9')):
            print("No")
            break
else:
    print("Yes")