class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # binary search
        # pick a row
        # bsearch on the row itself to find the number


        l, r = 0, len(matrix) - 1

        while l <= r:
            row = l + ((r - l) // 2)
            if target < matrix[row][0]:
                r = row - 1
            elif target > matrix[row][-1]:
                l = row + 1
            else:
                # found our row
                l, r = 0, len(matrix[row])
                while l <= r:
                    col = l + ((r - l) // 2)
                    if target < matrix[row][col]:
                        r = col - 1
                    elif target > matrix[row][col]:
                        l = col + 1
                    else:
                        return True
                
                return False
        return False    