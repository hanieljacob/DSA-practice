class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ''
        for string in strs:
            result += str(len(string)) + '#' + string
        return result
    def decode(self, s: str) -> List[str]:
        print(s)
        result = []
        curr_size = ''
        index = 0
        n = len(s)
        while index < n:
            while s[index]!='#':
                curr_size += s[index]
                index += 1
            size = int(curr_size)
            print(size)
            result.append(s[index+1:index+1+size])
            index = index+1+size
            curr_size=''
        return result