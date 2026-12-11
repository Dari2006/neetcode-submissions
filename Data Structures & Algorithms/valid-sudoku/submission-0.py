class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # use a hashset to check for duplicates
        rowMap = defaultdict(set)
        colMap = defaultdict(set)
        squareMap = defaultdict(set) 

        row = 0
        col = 0
        for row in range(9):
            for col in range(9):
                if board[row][col] > "0" and board[row][col] <= "9" :
                    if board[row][col] in rowMap[row]:
                        return False
                    rowMap[row].add(board[row][col])

                    if board[row][col] in colMap[col] :
                        return False
                    colMap[col].add(board[row][col])

                    if board[row][col] in squareMap[(row // 3, col // 3)]:
                        return False
                    squareMap[(row // 3, col // 3)].add(board[row][col])

        return True