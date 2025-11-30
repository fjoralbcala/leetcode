#Problem 217: Contains Duplicate
#O(n)
class Solution(object):
    def containsDuplicate(self, nums):
        hs = set()
        for x in nums:
            if x in hs:
                return True 
            hs.add(x) 
        return False