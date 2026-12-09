S = input()
AC = False
C = False
if S[0] == "A":
    if ord("a") <= ord(S[1]) <= ord("z") and ord("a") <= ord(S[-1]) <= ord("z"):
        for s in S[2:-1]:
            if ord("a") <= ord(s) <= ord("z"):
                continue
            elif s == "C":
                if C:
                    C = False
                    break
                C = True
            else:
                break
        if C:
            AC = True
print("AC" if AC else "WA")