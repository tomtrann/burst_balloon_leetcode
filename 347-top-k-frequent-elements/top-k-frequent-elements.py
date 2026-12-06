class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        hashmap = {} 
        for num in nums: 
            hashmap[num] = hashmap.get(num, 0) + 1
        
        res = []
        for i in range(k): 
            maxKey = max(hashmap, key = hashmap.get)  
            res.append(maxKey) 
            hashmap.pop(maxKey) 
        return res