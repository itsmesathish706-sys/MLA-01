# 8 Queens Problem using Backtracking

N = 8  # Size of the chessboard

# Function to print the board
def print_solution(board):
    for i in range(N):
        for j in range(N):
            print("Q" if board[i][j] == 1 else ".", end=" ")
        print()
    print()

# Function to check if a queen can be placed on board[row][col]
def is_safe(board, row, col):
    # Check this row on the left
    for i in range(col):
        if board[row][i] == 1:
            return False

    # Check upper diagonal on left side
    for i, j in zip(range(row, -1, -1), range(col, -1, -1)):
        if board[i][j] == 1:
            return False

    # Check lower diagonal on left side
    for i, j in zip(range(row, N), range(col, -1, -1)):
        if board[i][j] == 1:
            return False

    return True

# Solve N Queens using Backtracking
def solve_queens(board, col):
    # Base case: all queens are placed
    if col >= N:
        print_solution(board)
        return True

    res = False
    for i in range(N):
        if is_safe(board, i, col):
            # Place the queen
            board[i][col] = 1
            # Recur to place rest
            res = solve_queens(board, col + 1) or res
            # Backtrack if placing queen leads to no solution
            board[i][col] = 0
    return res

# Main function
def solve():
    board = [[0 for _ in range(N)] for _ in range(N)]
    if not solve_queens(board, 0):
        print("No solution exists.")

# Run the program
solve()
