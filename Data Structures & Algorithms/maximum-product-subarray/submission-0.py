from typing import List


class Solution:

  def maxProduct(self, nums: List[int]) -> int:
    res = nums[0]
    cur_max = nums[0]
    cur_min = nums[0]

    for num in nums[1:]:
      # Save cur_max before updating so cur_min uses the previous step's max
      temp_max = cur_max * num
      temp_min = cur_min * num

      cur_max = max(num, temp_max, temp_min)
      cur_min = min(num, temp_max, temp_min)
      res = max(res, cur_max)

    return res
