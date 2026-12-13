class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        dict = {}

        for num in nums:
            dict[num] = dict.get(num, 0) + 1
        
        temp = sorted(dict.items(), key=lambda x: x[1], reverse=True)

        top_k = (item[0] for item in temp[:k])
        
        return list(top_k)