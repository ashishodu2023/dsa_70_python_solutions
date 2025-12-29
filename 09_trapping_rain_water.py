"""Trapping Rain Water
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from typing import List

def trap_rain_water(height: List[int]) -> int:
    if not height:
        return 0
    l, r = 0, len(height) - 1
    lmax = rmax = 0
    water = 0
    while l < r:
        if height[l] <= height[r]:
            lmax = max(lmax, height[l])
            water += lmax - height[l]
            l += 1
        else:
            rmax = max(rmax, height[r])
            water += rmax - height[r]
            r -= 1
    return water

if __name__ == "__main__":
    print(trap_rain_water([0,1,0,2,1,0,1,3,2,1,2,1]))
