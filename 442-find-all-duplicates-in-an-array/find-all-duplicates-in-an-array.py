class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
         hashmap = {} 
         for num in nums: 
            hashmap[num] = hashmap.get(num, 0) + 1
         
         res = [] 
         for key, value in hashmap.items(): 
            if value == 2: 
                res.append(key)
         return res