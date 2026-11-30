class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        n=len(nums)
        if n==1:
            return nums[0]
        curr=sum(nums[:k])
        best=curr/k
        for i in range(k, n):
            curr=curr+nums[i]-nums[i-k]
            best=max(best, curr/k)
        return best