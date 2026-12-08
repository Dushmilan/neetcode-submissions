class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        """
        You are given a 9 x 9 Sudoku board board. A Sudoku board is valid if the following rules are followed:

            Each row must contain the digits 1-9 without duplicates.
            Each column must contain the digits 1-9 without duplicates.
            Each of the nine 3 x 3 sub-boxes of the grid must contain the digits 1-9 without duplicates.
            Return true if the Sudoku board is valid, otherwise return false

            Note: A board does not need to be full or be solvable to be valid.


        """
        valid_num = [1,2,3,4,5,6,7,8,9]
        # column check
        for i in range(len(board)):
            # check each row ( We can strip "." out of each row and put them into a set and compare both. If there are duplicate they won't be equal)
            col_list = [cell for cell in board[i] if cell != "."]
            col_set = set(col_list)
            if len(col_list) != len(col_set):
                return False
        # row check
        for j in range(len(board[0])):
            row_list = [board[i][j] for i in range(len(board)) if board[i][j] != "."]
            row_set = set(row_list)
            if len(row_list) != len(row_set):
                return False
        # 3x3 sub-box check
        for box_row in range(3):
            for box_col in range(3):
                box_list = []
                for i in range(3):
                    for j in range(3):
                        cell = board[box_row * 3 + i][box_col * 3 + j]
                        if cell != ".":
                            box_list.append(cell)
                box_set = set(box_list)
                if len(box_list) != len(box_set):
                    return False
        return True
    
        
        
        