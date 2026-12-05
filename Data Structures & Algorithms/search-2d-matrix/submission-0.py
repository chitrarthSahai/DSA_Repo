class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        L, R = 0, len(matrix) - 1

        while L <= R:
            mid = (L + R) // 2

            if target < matrix[mid][0]:
                R = mid - 1
            elif target > matrix[mid][-1]:
                L = mid + 1
            else:
                return self.binarySearch(matrix[mid], target)

        return False

    def binarySearch(self, arr: List[int], tgt: int):
        L, R = 0, len(arr) - 1

        while L <= R:
            mid = (L + R) // 2

            if tgt > arr[mid]:
                L = mid + 1
            elif tgt < arr[mid]:
                R = mid - 1
            else:
                return True
        
        return False