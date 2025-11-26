def solve(bo):
    find = find_empty(bo)
    if not find:
        print("✅ Solution Found!")
        return True
    else:
        row, col = find

    for i in range(1, 10):
        if valid(bo, i, (row, col)):
            bo[row][col] = i
            print(f"🔍 Trying {i} at ({row}, {col})")  # Debugging output

            if solve(bo):
                return True

            print(f"❌ Backtracking {i} at ({row}, {col})")  # Debugging output
            bo[row][col] = 0  # Reset the cell

    return False


def valid(bo, num, pos):
    #pos[0] =  rowindex
    #pos[1] =  columnindex
    # Check row
    for i in range(len(bo[0])):
        if bo[pos[0]][i] == num and pos[1] != i:
            return False
    # Check column
    for i in range(len(bo)):
        if bo[i][pos[1]] == num and pos[0] != i:
            return False
    # Check box
    box_x = pos[1] // 3#column
    box_y = pos[0] // 3#row
    for i in range(box_y*3, box_y*3 + 3):
        for j in range(box_x * 3, box_x*3 + 3):
            if bo[i][j] == num and (i,j) != pos:
                return False
    return True

def find_empty(bo):
    for i in range(len(bo)):
        for j in range(len(bo[0])):
            if bo[i][j] == 0:
                return (i, j)  # row, col
    return None
