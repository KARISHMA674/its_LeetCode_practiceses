from collections import defaultdict


class Solution(object):

  def smallestStringWithSwaps(self, s, pairs):
    """
        :type s: str
        :type pairs: List[List[int]]
        :rtype: str
        """
    n = len(s)
    parent = list(range(n))

    def find(i):
      if parent[i] != i:
        parent[i] = find(parent[i])
      return parent[i]

    def union(i, j):
      root_i = find(i)
      root_j = find(j)
      if root_i != root_j:
        parent[root_i] = root_j

    for u, v in pairs:
      union(u, v)

    groups = defaultdict(list)
    for i in range(n):
      groups[find(i)].append(i)

    res = list(s)
    for indices in groups.values():
      chars = [s[i] for i in indices]
      chars.sort()
      for idx, char in zip(indices, chars):
        res[idx] = char

    return "".join(res)