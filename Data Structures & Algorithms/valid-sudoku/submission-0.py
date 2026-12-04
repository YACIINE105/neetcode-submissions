class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_map = defaultdict(set)
        col_map = defaultdict(set)
        mat_map = defaultdict(set)

        for i in range(len(board)):
            for j in range(len(board)):
                val = board[i][j]

                if val==".":
                    continue
                if val in row_map[i]:
                    return False
                row_map[i].add(val)

                if val in col_map[j]:
                    return False
                col_map[j].add(val)

                box_key = (i//3, j//3)
                if val in col_map[box_key]:
                    return False
                col_map[box_key].add(val)

        return True