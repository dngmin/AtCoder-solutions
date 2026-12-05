H, W = map(int,input().split())
grid = list(input() for _ in range(H))
delete_cols = list()
while "."*W in grid:
    grid.pop(grid.index("."*W))
for j in range(W):
    for i in range(len(grid)):
        if grid[i][j] == '#':
            break
    else:
        delete_cols.append(j)
for i in range(len(grid)):
    for j in range(W):
        if not j in delete_cols:
            print(grid[i][j], end="")
    print("")