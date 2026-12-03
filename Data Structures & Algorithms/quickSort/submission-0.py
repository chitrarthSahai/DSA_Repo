# Definition for a pair.
class Pair:
    def __init__(self, key: int, value: str):
        self.key = key
        self.value = value
class Solution:
    def quickSort(self, pairs: List[Pair]) -> List[Pair]:
        
        return self.qs(pairs, 0, len(pairs) - 1)


    #implement a quickSort function
    def qs(self, pairs: List[Pair], start: int, end: int):
        if end - start + 1 <= 1:
            return pairs
        
        #question asks to take last element of subarray as pivot
        pvt = pairs[end]
        #left pointer to start of subarray
        left = start
        for i in range(start, end):
            if pairs[i].key < pvt.key:
                pairs[i], pairs[left] = pairs[left], pairs[i]
                #bump left only of element less that pvt was found
                left += 1
        #finally swap pvt with left
        pairs[end] = pairs[left]
        pairs[left] = pvt
        #recursively call qs to sort subarrays
        #quickSort left subarray
        self.qs(pairs, start, left - 1)
        #quickSort right subarray
        self.qs(pairs, left + 1, end)
        return pairs
