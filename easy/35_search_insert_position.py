# Problem: 35. Search Insert Position
#binarySearch
#O(logn)
class Solution(object):
    def searchInsert(self,nums,target):
        low = 0
        high = len(nums) - 1
        while low <= high:
            mid = (low + high) //2
            guess = nums[mid]
            if guess == target:
                return mid
            elif target > guess:  
                low = mid + 1
            else:
                high = mid - 1
        return low