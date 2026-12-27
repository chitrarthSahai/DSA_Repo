class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        #Set is a data structure that does not allow duplicates and also provides O(1) lookup time because it maintains hashable collection of elements.

        # The idea here is to maintain sets for each row and column and also sets for each 3x3 box. That means 9 sets for each row, 9 sets for each column and 9 sets for each box. As you start traversing the matrix using row and column counters (i,j). You check if the element was already seen in the set of that row counter or the set of that column counter or box set of that box index. (to calculate the box index use formula ((i//3) * 3) + (j//3), this gives a 3x3 unique box which an cell (i,j) belongs to). If the cell is found in any of the set, you return false, otherwise you add the cell to specific row set and column set and box set. If you reach the end of the matrix traversal, that means it's a valid sudoku.

        #Algo-
        #1. Initialize a list of row sets, list of column sets, list of box sets.
        # start a nested loop sequence i -> row. j -> column. assign cell = board[i][j] to get current cell value.
        # if cell is ".", simply continue the iteration as you don't need to do anything
        # calculate which box index the cell belong to using above formula.
        # now, check if cell exists in set for row i OR set of column j OR set of box index. If found return False, it's not a valid sudoku.
        # if above check did not run, add the cell to set of row i, set of column j, and set of box_index.
        # Outside the nested loop, return True. The nested loop only ends if the sudoku is valid.

        #Init sets
        # 9 sets as values of list i.e. List of sets.
        rows = [set() for _ in range(9)]
        columns = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        #start traversing the matrix
        for i in range(9):
            for j in range(9):
                cell = board[i][j]

                # if cell is .
                if cell == ".":
                    continue

                box_index = ((i // 3) * 3) + (j // 3)

                #check if valid sudoku and was it seen below in that row or column or box index
                if cell in rows[i] or cell in columns[j] or cell in boxes[box_index]:
                    return False #duplicated, so not valid

                #append the cell to respective sets.
                rows[i].add(cell)
                columns[j].add(cell)
                boxes[box_index].add(cell)
        
        return True #loop ended without failure, that means it's valid Sudoku