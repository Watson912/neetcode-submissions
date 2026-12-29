class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        for i in range(9):
            seen = set()
            row, col, square = set(), set(), set()
            for j in range(9):
                r = (i // 3) * 3 + j // 3
                c = (i % 3) * 3 + j % 3

                value = board[r][c]

                for value, seen in ((board[i][j], row),
                (board[j][i], col),
                (board[r][c], square)):

                    if value != ".":
                        
                        if value in seen:
                            return False

                        seen.add(value)
        
        return True
                