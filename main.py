def is_safe(board, row, col, n):
    # check column
    for i in range(row):
        if board[i][col] == 1:
            return False

    # check upper-left diagonal
    i, j = row - 1, col - 1
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # check upper-right diagonal
    i, j = row - 1, col + 1
    while i >= 0 and j < n:
        if board[i][j] == 1:
            return False
        i -= 1
        j += 1

    return True


def solve(board, row, n):
    if row == n:
        return True
    for col in range(n):
        if is_safe(board, row, col, n):
            board[row][col] = 1
            if solve(board, row + 1, n):
                return True
            board[row][col] = 0
    return False


if __name__ == "__main__":
    n = int(input("Enter the number of queens: "))
    board = [[0] * n for _ in range(n)]

    if solve(board, 0, n):
        print(f"\n✅ Solution found for {n}-Queens:\n")
        for row in board:
            print(" ".join("Q" if cell == 1 else "." for cell in row))
    else:
        print("❌ No solution found.")