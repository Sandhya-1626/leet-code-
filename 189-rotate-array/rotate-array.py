class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        k= k% len(nums)
        if k == 0:
            return
        count=[]
        for i in range(len(nums)-1,-1,-1):
            count.append(nums[i])

        result=count[:k][::-1]
        remaining=nums[:-k]
        nums[:]=result+remaining

        return count




