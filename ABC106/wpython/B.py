N = int(input())
output = 0
for n in range(1,N+1,2):
    count = 0
    for i in range(1,N+1,2):
        if n % i == 0:
            count += 1
    if count == 8:
        output += 1
print(output)