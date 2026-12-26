class Solution:

    def encode(self, strs: List[str]) -> str:
        ans = ""
        for s in strs:
            #insert unicode point for space for each string
            ans += 'sss' #adds code point of decimal 32 at the start of each string
            for char in s:
                padded_chars = str(ord(char)) + 'xxx' # 000 is code point for null character. we use this to spilt chars, helpful to change back to character when decoding
                ans += padded_chars

        return ans

    def decode(self, s: str) -> List[str]:

        ans = []

        for code in s.split('sss')[1:]:
            translation = [chr(int(char_code)) for char_code in code.split('xxx')[:-1]]
            ans.append(''.join(translation))

        return ans

