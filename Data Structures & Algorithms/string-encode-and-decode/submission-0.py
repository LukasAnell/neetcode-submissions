class Solution:

    def encode(self, strs: List[str]) -> str:
        output = ""
        for word in strs:
            length = len(word)
            delimiter = ":"
            output += str(length) + delimiter + word
        
        return output


    def decode(self, s: str) -> List[str]:
        delimiter = ":"
        i = 0
        output = []
        
        while i < len(s):
            amount = int(s[i])
            output.append(s[i + 2:i + amount + 2])
            i = i + amount + 2
        
        return output