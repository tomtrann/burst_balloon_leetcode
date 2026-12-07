class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        
        Set = set(nums)
        MaxCount = 0
        for num in Set:
            if (num - 1 not in Set):
                count = 1
                while (num + 1 in Set):
                    count += 1
                    num += 1
                MaxCount = max(MaxCount, count)
        return MaxCount