class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        g = {}

        for string in strs:

            sorted_string = ''.join(sorted(string))

            if sorted_string in g:
                g[sorted_string].append(string)
            else:
                g[sorted_string] = [string]

        return list(g.values())