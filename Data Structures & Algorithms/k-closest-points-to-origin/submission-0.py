class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        #My approach. List comprehension can be used to apply math to get a list of distances to the pair.
        # Sort using distance

        newArr = [(p[0], p[1], math.sqrt((p[0]*p[0]) + (p[1]*p[1]))) for p in points]

        newArr.sort(key= lambda x: x[2])

        #delete distance
        newArr = [[i[0], i[1]] for i in newArr]
        return newArr[:k]