# Towers of Hanoi using Recursion

def towers_of_hanoi(n, source, auxiliary, destination):
    if n == 1:
        print(f"Move disk 1 from {source} → {destination}")
        return
    # Step 1: Move n-1 disks from source to auxiliary
    towers_of_hanoi(n-1, source, destination, auxiliary)
    
    # Step 2: Move the largest disk from source to destination
    print(f"Move disk {n} from {source} → {destination}")
    
    # Step 3: Move n-1 disks from auxiliary to destination
    towers_of_hanoi(n-1, auxiliary, source, destination)

# Example: 3 disks
n = 3
print("Towers of Hanoi Solution:")
towers_of_hanoi(n, 'A', 'B', 'C')

