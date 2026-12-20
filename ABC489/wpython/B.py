N, M = map(int,input().split())
game = set()
for _ in range(M):
    A, B = map(int,input().split())
    game.add(min(A,B) * 1000 + max(A,B))
print(len(game))