S = input()
check = [False] * 123
for s in S:
    if not check[ord(s)]:
        check[ord(s)] = True
        print(s,end="")