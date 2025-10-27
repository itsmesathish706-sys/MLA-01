# Monkey and Banana Problem using BFS

from collections import deque

# Define the initial and goal states
initial_state = ("floor", "A", "B", "C", False)
# (Monkey position, Box position, Banana position, Monkey status, Has banana?)

# Goal: Monkey has banana (True)

def get_successors(state):
    monkey, box, banana, monkey_status, has_banana = state
    successors = []

    if has_banana:
        return successors  # Already reached goal

    # Move monkey to another location
    for pos in ['A', 'B', 'C']:
        if pos != monkey:
            successors.append(("floor", pos, box, banana, has_banana))

    # Push the box (only if monkey and box are at same location and on floor)
    if monkey == box and monkey_status == "floor":
        for pos in ['A', 'B', 'C']:
            if pos != box:
                successors.append(("floor", pos, pos, banana, has_banana))

    # Climb the box
    if monkey == box and monkey_status == "floor":
        successors.append(("on_box", box, banana, monkey_status, has_banana))

    # Grab banana (if on box and at banana location)
    if monkey == banana and monkey_status == "on_box":
        successors.append(("on_box", box, banana, monkey_status, True))

    return successors

def bfs_monkey_banana():
    queue = deque([initial_state])
    visited = set()
    while queue:
        state = queue.popleft()
        print("Visiting:", state)

        monkey, box, banana, monkey_status, has_banana = state
        if has_banana:
            print("\n✅ Goal reached! Monkey got the banana!")
            return True

        visited.add(state)
        for next_state in get_successors(state):
            if next_state not in visited:
                queue.append(next_state)

    print("\n❌ No solution found.")
    return False

# Run the BFS search
bfs_monkey_banana()
