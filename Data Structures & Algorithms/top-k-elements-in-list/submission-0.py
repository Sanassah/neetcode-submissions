from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict_ans = defaultdict(int)
        ans = []
        for num in nums:
            dict_ans[num] += 1


        while len(ans) < k:
            ans.append(max(dict_ans, key=dict_ans.get))
            del dict_ans[max(dict_ans, key=dict_ans.get)]
        
        return ans
                 
            