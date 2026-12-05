class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        n = len(s)
        char_counts = defaultdict(int)
        max_count = 0
        result = 0
        for r in range(n):
            curr = s[r]
            char_counts[curr] += 1
            max_count = max(max_count, char_counts[curr])
            while r-l+1 - max_count > k:
                char_counts[s[l]] -= 1
                l += 1
            result = max(result, r-l+1)
            
        return result
        