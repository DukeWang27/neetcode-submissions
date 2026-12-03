import collections

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        cols = collections.defaultdict(set)
        rows = collections.defaultdict(set)
        grids = collections.defaultdict(set) #key = (r/3, c/3)

        for r in range(9): #we iterate through the rows as the outside loop
            for c in range(9): #we iteratere through the cols as the inside loop so after each row we go down the cols
                if board[r][c] == ".": #this if statement is just basically saying that if we encounter a "." which is a non integer then we will continue down the string
                    continue
                if (board[r][c] in rows[r] or
                    board[r][c] in cols[c] or 
                    board[r][c] in grids[(r // 3, c // 3)]):
                    return False
                cols[c].add(board[r][c])
                rows[r].add(board[r][c])
                grids[(r // 3, c // 3)].add(board[r][c])
        return True