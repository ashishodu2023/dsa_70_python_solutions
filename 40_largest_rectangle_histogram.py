"""Largest Rectangle in Histogram
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from typing import List

def largest_rectangle_area(heights: List[int]) -> int:
    st = []
    ans = 0
    a = heights + [0]
    for i, h in enumerate(a):
        while st and a[st[-1]] > h:
            height = a[st.pop()]
            left = st[-1] if st else -1
            width = i - left - 1
            ans = max(ans, height * width)
        st.append(i)
    return ans

if __name__ == "__main__":
    print(largest_rectangle_area([2,1,5,6,2,3]))
