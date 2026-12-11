class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        length = len(nums)
        ans = (2 * length) * [0]

        for idx, num in enumerate(nums):
            ans[idx] = num
            ans[idx + length] = num

        return ans
        