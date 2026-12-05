# 605. Can Place Flowers
# https://leetcode.com/problems/can-place-flowers/
# Idea: go through each plot once. Plant a flower (set it to 1, n -= 1) if the plot is empty
#       and both neighbours are empty, treating anything outside the bed as empty.
#       Stop early once n reaches 0. Return whether n == 0 at the end. Handle the edges with (i == 0 or fb[i-1] == 0)
#       and (i == len - 1 or fb[i+1] == 0). Short-circuit `or` avoids index errors and also
#       covers a bed of length 1.
# Time: O(n)   Space: O(1), modifies the input in place

class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        for i in range(len(flowerbed)):
            if (n == 0):
                break
            if ((flowerbed[i] == 0) and ((i == 0) or (flowerbed[i - 1] == 0)) and ((i == len(flowerbed) - 1) or (flowerbed[i + 1] == 0))):
                flowerbed[i] = 1
                n -= 1
        if (n == 0):
            return True
        else:
            return False