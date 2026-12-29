class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        left = 0
        right = 1
        current = 1
        result = []

        A = sorted(set(nums))

        for i in range(len(A) - 1):
            if A[right] - A[left] == 1:
                current = current + 1
                right = right + 1
                left = left + 1
            else:
                result.append(current)
                right = right + 1
                left = left + 1
                current = 1

        result.append(current)

        return max(result)
        