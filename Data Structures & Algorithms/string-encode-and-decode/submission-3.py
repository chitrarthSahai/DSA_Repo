class Solution:

    def encode(self, strs: List[str]) -> str:
        #Time complexity of the previous solution was O(L+N)^2 where L is total character an N is number of strings, this is because of the += operation we are doing to the answer string, this makes python copy over all the characters of ans to append something to it and we are doing it 2 times inside the loop, the better alternative is to maintain a list which gives us O(1) append time and then finally use join to return encoded string
        ans = []
        for s in strs:
            #insert unicode point for space for each string
            ans.append('sss') #adds sss string to seperate sentences in strs
            for char in s:
                padded_chars = str(ord(char)) + 'xxx' # add xxx to split characters.
                ans.append(padded_chars)

        return ''.join(ans)

    def decode(self, s: str) -> List[str]:

        ans = []

        for code in s.split('sss')[1:]:
            translation = [chr(int(char_code)) for char_code in code.split('xxx')[:-1]]
            ans.append(''.join(translation))

        return ans

