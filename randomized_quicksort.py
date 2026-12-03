from collections.abc import Iterator
from sort_base import Sort
import random

class RandomizedQuickSort(Sort):
    def _sort_frames(self, p: int, r: int) -> Iterator[tuple[list[int], list[int]]]:
        while p < r:
            q = self.randomized_partition(p, r)
            yield self.arr.copy(), list(range(p, r + 1))
            yield from self._sort_frames(p, q - 1)
            p = q + 1

    def randomized_partition(self, p: int, r: int) -> int:
        i: int = random.randint(p, r)
        self.swap_array_values(r, i)
        return self.partition(p, r)

    def partition(self, p: int, r: int) -> int:
        x = self.arr[r]
        i = p - 1
        for j in range(p, r):
            self.comparisons += 1
            if self.arr[j] <= x:
                i = i + 1
                self.swap_array_values(i, j)
        self.swap_array_values(i + 1, r)
        return i + 1