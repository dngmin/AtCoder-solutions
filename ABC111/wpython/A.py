n = input()
for N in n:
    if N in ["1", "9"]:
        print(10-int(N), end = "")
    else: print(N, end = "")