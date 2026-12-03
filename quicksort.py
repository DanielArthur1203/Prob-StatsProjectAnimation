from collections.abc import Iterator

from sort_base import Sort

class Quicksort(Sort):
    def _sort_frames(self, p: int, r: int) -> Iterator[tuple[list[int], list[int]]]:
        while p < r:
            q = self.partition(p, r)
            yield self.arr.copy(), list(range(p, r + 1))
            yield from self._sort_frames(p, q - 1)
            p = q + 1
    
    def partition(self, p: int, r: int) -> int:
        #forces bad pivot choice
        min_index = p
        for j in range(p + 1, r + 1):
            self.comparisons += 1
            if self.arr[j] < self.arr[min_index]:
                min_index = j
        self.swap_array_values(min_index, r)

        x = self.arr[r]
        i = p - 1
        for j in range(p, r):
            self.comparisons += 1
            if self.arr[j] <= x:
                i = i + 1
                self.swap_array_values(i, j)
        self.swap_array_values(i + 1, r)
        return i + 1
