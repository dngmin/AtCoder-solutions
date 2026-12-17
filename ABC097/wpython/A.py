a, b, c, d = map(int,input().split())
if (c-a)**2 <= d**2:
    print("Yes")
elif (b-a)**2 <= d**2 and (b-c)**2 <= d**2:
    print("Yes")
else:
    print("No")