class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        tally = {};
        for i in s:
            tally[i] = tally.get(i,0) + 1
        
        for i in t:
            tally[i] = tally.get(i,0) - 1
        for i in tally:
            if tally[i] != 0:
                return False;
        return True;