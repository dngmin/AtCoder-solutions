S = input()
output = 0
for s in S:
    output += 1 if s == "+" else -1
print(output)