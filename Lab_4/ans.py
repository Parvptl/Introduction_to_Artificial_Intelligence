import pycosat

def var(i, j, k):
    """Assigns a unique number to each (row, column, digit) combination."""
    return (i - 1) * 81 + (j - 1) * 9 + k

def sudoku_cnf(puzzle):
    """Generates CNF constraints for the Sudoku puzzle."""
    clauses = []
    
    for i in range(1, 10):     #  Each cell must contain at least one digit
        for j in range(1, 10):
            clauses.append([var(i, j, k) for k in range(1, 10)])
            
            for k1 in range(1, 10):    #Each cell must have at most one digit
                for k2 in range(k1 + 1, 10):
                    clauses.append([-var(i, j, k1), -var(i, j, k2)])
    
   
    for i in range(1, 10):    #  Each row must contain each digit exactly once
        for k in range(1, 10):
            clauses.append([var(i, j, k) for j in range(1, 10)])
            for j1 in range(1, 10):
                for j2 in range(j1 + 1, 10):
                    clauses.append([-var(i, j1, k), -var(i, j2, k)])
    

    for j in range(1, 10):   # Each column must contain each digit exactly once
        for k in range(1, 10):
            clauses.append([var(i, j, k) for i in range(1, 10)])
            for i1 in range(1, 10):
                for i2 in range(i1 + 1, 10):
                    clauses.append([-var(i1, j, k), -var(i2, j, k)])
    
    
    for I in [1, 4, 7]:  #  Each 3x3 block must contain each digit exactly once
        for J in [1, 4, 7]:
            for k in range(1, 10):
                block_cells = [var(i, j, k) for i in range(I, I + 3) for j in range(J, J + 3)]
                clauses.append(block_cells)
                for idx in range(len(block_cells)):
                    for jdx in range(idx + 1, len(block_cells)):
                        clauses.append([-block_cells[idx], -block_cells[jdx]])
    
    for i in range(1, 10):    # Add given clues
        for j in range(1, 10):
            ch = puzzle[(i - 1) * 9 + (j - 1)]
            if ch in "123456789":
                clauses.append([var(i, j, int(ch))])
    
    return clauses

def solve_sudoku(puzzle):
    """Solves the Sudoku puzzle and returns the solution as a string."""
    cnf = sudoku_cnf(puzzle)
    solution = pycosat.solve(cnf)
    
    if solution == "UNSAT":
        return None
    
    grid = [[0] * 9 for _ in range(9)]
    for v in solution:
        if v > 0:    # Ignore negative values (they represent false conditions)
            v0 = v - 1
            i = v0 // 81 + 1
            j = (v0 % 81) // 9 + 1
            k = (v0 % 9) + 1
            grid[i - 1][j - 1] = k
    
    return "".join(str(cell) for row in grid for cell in row)   # Convert the grid back to a string

def main():
    """Runs the Sudoku solver on a user-provided puzzle."""

    input_file = input("Enter the input file name: ")
    
    try:
        with open(input_file, "r") as f:
            puzzles = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print("File not found! Please enter a valid file name.")
        return
    
    solutions = []
    for puzzle in puzzles:
        sol = solve_sudoku(puzzle)
        if sol:
            solutions.append(sol)
        else:
            solutions.append("UNSOLVABLE")
    
    output_file = "sudoku_output.txt"
    with open(output_file, "w") as f:
        for sol in solutions:
            f.write(sol + "\n")    # Write each solution to a new line
    
    print("Solutions written to", output_file)

if __name__ == "__main__":
    main()

