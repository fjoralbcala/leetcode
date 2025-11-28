#Problem 242: Valid Anagram
#O(n)
class Solution(object):
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False
        lists = list(s)
        listt = list(t)
        lists.sort()
        listt.sort()
        if lists == listt:
            return True
        return False