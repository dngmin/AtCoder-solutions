N, M, X, Y = map(int,input().split())
x_max = max(list(map(int,input().split())))
y_min = min(list(map(int,input().split())))
if X >= Y or x_max >= y_min or x_max >= Y or y_min <= X:
    print("War")
else:
    print("No War")