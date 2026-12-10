class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for i in range(9)]
        cols = [set() for i in range(9)]
        boxes = [set() for i in range(9)]

        for r in range(9):
            for c in range(9):
                v = board[r][c]
                if v == '.':
                    continue

                box_i = r // 3 * 3 + c // 3
                if v in rows[r] or v in cols[c] or v in boxes[box_i]:
                    return False
                
                rows[r].add(v)
                cols[c].add(v)
                boxes[box_i].add(v)
        
        return True