N = int(input())
S = input()
for s in S:
    print("Alpha" if s == "A" else "Bravo" if s == "B" else "Charlie", end = " ")