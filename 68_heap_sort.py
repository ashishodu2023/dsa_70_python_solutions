"""Heap Sort
Source: DSA_Questions.pdf
"""

from __future__ import annotations

from typing import List

def heap_sort(arr: List[int]) -> List[int]:
    a = arr[:]
    n = len(a)

    def heapify(i: int, size: int) -> None:
        while True:
            largest = i
            l = 2*i + 1
            r = 2*i + 2
            if l < size and a[l] > a[largest]:
                largest = l
            if r < size and a[r] > a[largest]:
                largest = r
            if largest == i:
                return
            a[i], a[largest] = a[largest], a[i]
            i = largest

    for i in range(n//2 - 1, -1, -1):
        heapify(i, n)

    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        heapify(0, end)

    return a

if __name__ == "__main__":
    print(heap_sort([12,11,13,5,6,7]))
