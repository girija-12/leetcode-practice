class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count=0
        tot=0
        freq={0:1}
        for i in nums:
            tot+=i
            if tot-k in freq:
                count+=freq[tot-k]
            freq[tot]=freq.get(tot, 0)+1
        return count