class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        for row in range(9):
            seen = set()
            for col in range(9):
                if board[row][col] == ".":
                    continue
                else:
                    if board[row][col] in seen:
                        return False
                    else:
                        seen.add(board[row][col])

        for row in range(9):
            seen = set()
            for col in range(9):
                if board[col][row] == ".":
                    continue
                else:
                    if board[col][row] in seen:
                        return False
                    else:
                        seen.add(board[col][row])

        for row in range(0, 9, 3):
            for col in range(0, 9, 3):
                seen = set()

                for i in range(row, row + 3):
                    for j in range(col, col + 3):
                        if board[i][j] == ".":
                            continue
                        else:
                            if board[i][j] in seen:
                                return False
                            else:
                                seen.add(board[i][j])
                        
        return True

        