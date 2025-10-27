# Sliding Puzzle using simple moves
def print_board(board):
    for row in board:
        print(row)
    print()

# Example initial and goal state
initial = [[1, 6, 5],
           [7, 3, 8],
           [4, 2, 0]]  # 0 represents empty space

goal = [[1, 2, 3],
        [4, 5, 6],
        [7, 8, 0]]

print("Initial State:")
print_board(initial)
print("Goal State:")
# %%
print_board(goal)
