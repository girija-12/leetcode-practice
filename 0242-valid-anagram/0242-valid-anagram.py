class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        c={}
        if len(s)!=len(t):
            return False
        for a, b in zip(s, t):
            c[a]=c.get(a, 0)+1
            c[b]=c.get(b, 0)-1
        return all(val==0 for val in c.values())