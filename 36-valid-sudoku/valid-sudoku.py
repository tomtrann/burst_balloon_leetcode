class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        boardRow = defaultdict(set)
        boardCol = defaultdict(set)
        boardBox = defaultdict(set)

        for i in range(9): 
            for j in range(9): 
                if board[i][j] == ".": 
                    continue
                if (board[i][j] in boardRow[i] or 
                   board[i][j] in boardCol[j] or 
                   board[i][j] in boardBox[i // 3 , j // 3]):
                    return False
                boardRow[i].add(board[i][j])
                boardCol[j].add(board[i][j])
                boardBox[i // 3, j // 3].add(board[i][j])
        return True 