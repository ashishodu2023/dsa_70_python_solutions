"""Next Greater Element
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from typing import List

def next_greater_elements(nums: List[int]) -> List[int]:
    res = [-1] * len(nums)
    st = []
    for i in range(len(nums) - 1, -1, -1):
        while st and st[-1] <= nums[i]:
            st.pop()
        res[i] = st[-1] if st else -1
        st.append(nums[i])
    return res

if __name__ == "__main__":
    print(next_greater_elements([4,5,2,25]))
