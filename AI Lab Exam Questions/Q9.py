def manhattan(current, goal):
    """Simple Manhattan distance calculation"""
    # Find where each tile should be in goal state
    goal_pos = {}
    for i in range(3):
        for j in range(3):
            goal_pos[goal[i][j]] = (i, j)
    
  #  print(goal_pos)
     # Calculate total distance
    dist = 0
    for i in range(3):
        for j in range(3):
            tile = current[i][j]
            if tile != 0:
                gi, gj = goal_pos[tile]
                dist += abs(i - gi) + abs(j - gj)
    
    return dist

# Test
goal = [[1,2,3],[4,5,6],[7,8,0]]
current = [[1,2,3],[4,0,5],[7,8,6]]

print("Manhattan distance:", manhattan(current, goal))