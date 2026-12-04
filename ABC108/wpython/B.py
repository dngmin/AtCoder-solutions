x1, y1, x2, y2 = map(int,input().split())
normal_x, normal_y = [-(y2-y1), x2-x1]
print(x2+normal_x, y2+normal_y, x1+normal_x, y1+normal_y)