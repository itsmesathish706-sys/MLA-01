# Water Jug Problem using BFS

from collections import deque

def water_jug_problem(jug1_capacity, jug2_capacity, target):
    # Using a queue for BFS
    visited = set()
    queue = deque()
    
    # Initial state: both jugs empty
    queue.append((0, 0))
    
    while queue:
        x, y = queue.popleft()

        # If target is reached
        if x == target or y == target:
            print("Solution found:")
            print(f"Jug1: {x} liters, Jug2: {y} liters")
            return True

        # Skip already visited states
        if (x, y) in visited:
            continue
        visited.add((x, y))

        # All possible operations
        possible_states = [
            (jug1_capacity, y),          # Fill jug1
            (x, jug2_capacity),          # Fill jug2
            (0, y),                      # Empty jug1
            (x, 0),                      # Empty jug2
            # Pour jug1 -> jug2
            (x - min(x, jug2_capacity - y), y + min(x, jug2_capacity - y)),
            # Pour jug2 -> jug1
            (x + min(y, jug1_capacity - x), y - min(y, jug1_capacity - x))
        ]

        # Add new states to queue
        for state in possible_states:
            if state not in visited:
                queue.append(state)
                print(f"Visiting state: {state}")

    print("No solution possible.")
    return False


# Example: jug1 = 4 liters, jug2 = 3 liters, target = 2 liters
water_jug_problem(4, 3, 2)
