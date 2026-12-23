class Solution:

    def encode(self, strs: List[str]) -> str:
        output = ''
        for s in strs:
            output = output + str(len(s)) + '#' + s
        
        return output

    def decode(self, s: str) -> List[str]:
        i = 0
        output = []
        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            n = int(s[i:j])
            i = j + 1
            output.append(s[i:i+n])
            i += n
        
        return output
