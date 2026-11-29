from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        res=defaultdict(list)
        for word in strs:
            freq=[0]*26
            for ch in word:
                freq[ord(ch)-ord('a')]+=1
            res[tuple(freq)].append(word)
        return list(res.values())