class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counter = defaultdict(int)
        for char in s:
            counter[char] += 1
        for char in t:
            counter[char] -= 1
            if counter[char] == -1:
                return False
        return sum(counter.values()) == 0