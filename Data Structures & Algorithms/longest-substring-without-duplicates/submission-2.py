class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_len, l = 0, 0
        hash_set = set()
        n = len(s)
        for r, value in enumerate(s):
            while value in hash_set:
                hash_set.remove(s[l])
                l += 1
            hash_set.add(value)
            max_len = max(max_len, r-l+1)
        return max_len

