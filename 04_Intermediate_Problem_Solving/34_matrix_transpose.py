rows = int(input("Rows: "))
cols = int(input("Columns: "))
matrix = [list(map(int, input().split())) for _ in range(rows)]
transpose = [[matrix[r][c] for r in range(rows)] for c in range(cols)]
for row in transpose:
    print(*row)
