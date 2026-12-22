class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        c=[]
        for i in nums1:
            if i in nums2:
                c.append(i)
                nums2.remove(i)
        return c