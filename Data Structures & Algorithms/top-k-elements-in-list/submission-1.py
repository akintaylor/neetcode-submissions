class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hash_map = {}
        top_values = []

        for i in nums:
            if i in hash_map:
                hash_map[i] += 1
            else:
                hash_map[i] = 1     

        # Sort the keys by their frequency in descending order and select the top k
        sorted_keys = sorted(hash_map, key=lambda x: hash_map[x], reverse=True)

        # Append the top k elements to the result list
        for i in range(k):
            top_values.append(sorted_keys[i])


        return top_values