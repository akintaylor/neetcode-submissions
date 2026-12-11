class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prev_map = {}

        for index, num in enumerate(nums):
            complement = target - num

            if complement in prev_map:
                return [prev_map[complement], index]

            prev_map[num] = index

        return