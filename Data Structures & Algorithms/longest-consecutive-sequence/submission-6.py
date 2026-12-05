class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        nums_set = set(nums)
        max_size = 1
        for num in nums:
            if num-1 in nums_set:
                continue
            curr_size = 1
            while num+1 in nums_set:
                curr_size += 1
                num += 1
                max_size = max(max_size, curr_size)
        return max_size
        