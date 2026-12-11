class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = {}  # Regular dictionary

        for s in strs:
            count = [0] * 26  # Count of characters
            for c in s:
                count[ord(c) - ord("a")] += 1  # Calculate frequency of each character
            
            key = tuple(count)  # Convert the count list to a tuple to use it as a key
            
            # Manually check if the key exists in the dictionary
            if key not in res:
                res[key] = []  # Initialize an empty list if the key doesn't exist
                
            res[key].append(s)  # Append the string to the list for that key
        
        return res.values()  # Return the grouped anagrams as a list of lists