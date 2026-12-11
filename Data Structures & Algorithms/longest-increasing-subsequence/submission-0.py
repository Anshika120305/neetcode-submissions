from bisect import bisect_left
from typing import List


class Solution:

  def lengthOfLIS(self, nums: List[int]) -> int:
    tails = []

    for num in nums:
      idx = bisect_left(tails, num)
      if idx == len(tails):
        tails.append(num)
      else:
        tails[idx] = num

    return len(tails)
