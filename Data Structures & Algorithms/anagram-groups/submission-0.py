from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = []
        ans_dict = defaultdict(list)
        for word in strs:
            ans_dict["".join(sorted(word))].append(word)
        return list(ans_dict.values())