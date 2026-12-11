class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        results = []
        hm = {}

        for string in strs:
            sorted_string = ''.join(sorted(string))
            if sorted_string in hm:
                hm[sorted_string].append(string)
            else:
                hm[sorted_string] = [string]

        for value in hm.values():
            results.append(value)

        return results