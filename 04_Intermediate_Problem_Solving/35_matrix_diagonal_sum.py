n = int(input("Square matrix size: "))
matrix = [list(map(int, input().split())) for _ in range(n)]
primary = sum(matrix[i][i] for i in range(n))
secondary = sum(matrix[i][n - 1 - i] for i in range(n))
print("Primary:", primary)
print("Secondary:", secondary)
