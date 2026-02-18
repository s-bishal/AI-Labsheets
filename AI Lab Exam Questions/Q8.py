def misplaced_tiles_heuristic(current, goal):
    """Calculate number of misplaced tiles (excluding empty space)"""
    misplaced = 0
    for i in range(3):
        for j in range(3):
            if current[i][j] != 0 and current[i][j] != goal[i][j]:
                misplaced += 1
    return misplaced

# Goal state (solved puzzle)
goal = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 0]
]

# One puzzle to check
current = [
    [1, 2, 3],
    [4, 0, 5],
    [7, 8, 6]
]

# Print goal state
print("GOAL STATE:")
for row in goal:
    print(row)

# Print current state
print("\nCURRENT STATE:")
for row in current:
    print(row)

# Calculate and print heuristic
result = misplaced_tiles_heuristic(current, goal)
print(f"\nMisplaced Tiles Heuristic: {result}")