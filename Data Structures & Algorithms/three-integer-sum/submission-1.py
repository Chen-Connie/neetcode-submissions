class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        result = []
        seen = set()

        for i in range(len(nums) - 2):
            left = i + 1
            right = len(nums) - 1

            while left < right:
                total = nums[i] + nums[left] + nums[right]

                if total < 0:
                    left += 1

                elif total > 0:
                    right -= 1

                else:
                    triplet = (nums[i], nums[left], nums[right])

                    if triplet not in seen:
                        seen.add(triplet)
                        result.append(list(triplet))

                    left += 1
                    right -= 1

        return result