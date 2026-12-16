class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        n = len(nums)
        slow, fast = 0, 0
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast: break
        
        slow2 = 0
        while slow2 != fast:
            slow2 = nums[slow2]
            fast = nums[fast]
        
        return slow2
