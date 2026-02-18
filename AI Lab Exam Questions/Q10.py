def tic_tac_toe_heuristic(board):
    # All winning lines
    lines = [
        [(0,0),(0,1),(0,2)], [(1,0),(1,1),(1,2)], [(2,0),(2,1),(2,2)],  # rows
        [(0,0),(1,0),(2,0)], [(0,1),(1,1),(2,1)], [(0,2),(1,2),(2,2)],  # cols
        [(0,0),(1,1),(2,2)], [(0,2),(1,1),(2,0)]  # diagonals
    ]
    
    score = 0
    for line in lines:
        x = 0
        o = 0
        for r,c in line:
            if board[r][c] == 'X': x += 1
            elif board[r][c] == 'O': o += 1
        
        if x > 0 and o > 0: continue
        if x == 3: return 100
        if o == 3: return -100
        if x == 2: score += 10
        if o == 2: score -= 10
        if x == 1: score += 1
        if o == 1: score -= 1
    
    return score

# Get input
print("Enter Tic-Tac-Toe board (3 rows, use X, O, or space):")

row1 = input("Enter row 1").split()
row2 = input("Enter row 2").split()
row3 = input("Enter row 3").split()


board = [row1,row2,row3]



# Print board
print("\nBoard:")
for row in board:
    print(" | ".join(row))
    print("-" * 9)

# Calculate heuristic
h = tic_tac_toe_heuristic(board)
print(f"\nHeuristic value: {h}")
if h== 100: print("X wins")
elif h== -100 : print("Y wins")
elif h > 50: print("X is winning!")
elif h < -50: print("O is winning!")
else: print(f"Favors {'X' if h>0 else 'O' if h<0 else 'Neither'}")