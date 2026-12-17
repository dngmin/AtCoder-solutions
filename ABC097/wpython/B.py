X = int(input())
maximum = 1
for b in range(2,int(X**(0.5)+1)):
    p = 2
    while b**p <=X:
        maximum = max(maximum, b**p)
        p+=1
print(maximum)