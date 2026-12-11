class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        # [2,4,5,3,1,2] [] 
        # [4,5,3,1,2] [2] 
        # [5,3,1,2] [4,4]
        # [3,1,2] [5,5,5]
        # [1,2] [5,5,3]
        right_max = -1 

        for i in range(len(arr) - 1, -1, -1):
            new_max = max(right_max, arr[i])
            arr[i] = right_max
            right_max = new_max

        return arr