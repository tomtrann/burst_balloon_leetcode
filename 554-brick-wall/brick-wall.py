class Solution:
    def leastBricks(self, wall: List[List[int]]) -> int:
        hashmap = {0: 0}
        for r in wall:
            total = 0
            for b in r[:-1]: 
                total += b
                hashmap[total] = hashmap.get(total, 0) + 1
        return len(wall) - max(hashmap.values())
 

                 
            