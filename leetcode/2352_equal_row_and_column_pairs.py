# 2352. Equal Row and Column Pairs
# https://leetcode.com/problems/equal-row-and-column-pairs/
# Idea: brute force. For each column i, build it as a list (tmp = [grid[j][i] for j]).
#       Then compare it element by element with every row, and break at the first
#       mismatch. If no mismatch is found (diff stays 0), count the pair.
# Learnt: Optimal O(n^2), hash map: count rows with cou[tuple(row)] += 1 (lists can't be
#       dict keys because they're mutable; tuples can). Then for col in zip(*grid), add
#       cou.get(col, 0). zip(*grid) transposes: * passes each row as a separate argument
#       and zip groups the i-th elements, giving the columns as tuples. Counting
#       matters because identical rows each pair with a matching column.
# Note: my first idea was to filter the candidate rows element by element for each
#       column (keep only rows whose k-th element matches col[k]). It's faster on
#       average, but still O(n^3) worst case (identical rows all survive every step).
#       To fix it, do the filtering once with a trie: insert each row as a path
#       (one level per position, one branch per value, count at the end). Then walk
#       each column down the trie in O(n). Total O(n^2), same as the hash map.
# Time: O(n^3) (mine), O(n^2) (hash map / trie)   Space: O(n) (mine), O(n^2) (hash map / trie)

class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        n = len(grid)
        cnt = 0
        for i in range(n):
            tmp = []
            for j in range(n):
                tmp.append(grid[j][i])
            for z in grid:
                diff = 0
                for a in range(n):
                    if z[a] != tmp[a]:
                        diff = 1
                        break
                if not diff:
                    cnt += 1
        return cnt
