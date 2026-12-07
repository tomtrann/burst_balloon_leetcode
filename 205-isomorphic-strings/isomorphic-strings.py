class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        hashmaps = {} 
        hashmapt = {} 

        for i in range(len(s)):
            if (s[i] in hashmaps and hashmaps[s[i]] != t[i] or
                t[i] in hashmapt and hashmapt[t[i]] != s[i]): 
                return False
            
            hashmaps[s[i]] = t[i]
            hashmapt[t[i]] = s[i]
        return True
            

