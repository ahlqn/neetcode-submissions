class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        self.row = -1

        # find the row first
        def findNeededRow(matrix):
            lo, hi = 0, len(matrix) - 1
            while lo <= hi:
                mid = (hi - lo) // 2 + lo
                tmp = len(matrix[mid]) - 1
                if matrix[mid][0] <= target and target <= matrix[mid][tmp]:
                    self.row = mid
                    lo = hi + 1
                elif matrix[mid][0] > target:
                    hi = mid - 1
                else: # matrix[mid][tmp] < target
                    lo = mid + 1

        findNeededRow(matrix)
        if self.row == -1: return False

        row = matrix[self.row]
        # binary search within row
        lo, hi = 0, len(row) - 1
        while lo <= hi:
            mid = (hi - lo) // 2 + lo
            if row[mid] == target:
                return True
            elif row[mid] > target:
                hi = mid - 1
            else:
                lo = mid + 1
        return False
