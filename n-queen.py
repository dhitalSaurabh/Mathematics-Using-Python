def solve_n_queens(n):
    cols = []   # cols[r] = column of the queen in row r

    def is_safe(row, col):
        for r, c in enumerate(cols):
            if c == col or abs(c - col) == abs(r - row):
                return False
        return True

    def place(row):
        if row == n:
            return True
        for col in range(n):
            if is_safe(row, col):
                cols.append(col)
                if place(row + 1):
                    return True
                cols.pop()          # backtrack
        return False

    return cols if place(0) else None

sol = solve_n_queens(4)
print(sol)   # [1, 3, 0, 2]
for c in sol:
    print(' '.join('Q' if i == c else '.' for i in range(4)))