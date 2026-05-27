class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = {}
        for word in strs:
            sort_str = "".join(sorted(word))
            if sort_str in group:
                group[sort_str].append(word)
            else:
                group[sort_str] = [word]
        
        result = []
        for _, val in group.items():
            result.append(val)
        return result
        