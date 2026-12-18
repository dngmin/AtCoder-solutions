A, B, C = map(int,input().split())
K = int(input())
maxABC = max(A,B,C)
print(sum([A,B,C]) - maxABC + maxABC*(2**K))