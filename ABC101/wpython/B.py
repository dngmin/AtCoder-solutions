N = int(input())
n = N
Sn = 0
while n > 0:
    Sn += n%10
    n = n//10
print("Yes" if N % Sn == 0 else "No")