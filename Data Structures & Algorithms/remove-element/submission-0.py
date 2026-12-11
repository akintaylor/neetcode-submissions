class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        pointer = 0
        k = len(nums)

        while pointer < k:
            if nums[pointer] == val:
                k -= 1
                nums[pointer] = nums[k]
            if nums[pointer] != val:
                pointer += 1

        return k
