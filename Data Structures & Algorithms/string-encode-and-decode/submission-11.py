DELIMITER = '!'
class Solution:
    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for s in strs:
            length = len(s)
            encoded += str(length) + DELIMITER + s
        
        print(encoded)

        return encoded
    def decode(self, s: str) -> List[str]:
        words = []
        i = 0
        while i < len(s):
            limit = s.find(DELIMITER, i)
            length = int(s[i:limit])
            print(length)
            i = limit + 1
            word = s[i:i + length]
            print(word)
            words.append(word)
            i = i + length
        return words