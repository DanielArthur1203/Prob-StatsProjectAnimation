from abc import ABC, abstractmethod
from collections.abc import Iterator

class Sort(ABC):
    def __init__(self, arr: list[int]) -> None:
        self.arr = arr
        self.comparisons = 0
        self.swaps = 0

    @property
    def total_operations(self) -> int:
        return self.comparisons + self.swaps

    def swap_array_values(self, i: int, j: int) -> None:
        if i != j:
            self.arr[i], self.arr[j] = self.arr[j], self.arr[i]
            self.swaps += 1

    def sort_frames(self, p: int, r: int) -> Iterator[tuple[list[int], list[int]]]:
        self.comparisons = 0
        self.swaps = 0
        yield self.arr.copy(), []
        yield from self._sort_frames(p, r)

    @abstractmethod
    def _sort_frames(self, p: int, r: int) -> Iterator[tuple[list[int], list[int]]]:
        pass

    def sort(self, p: int, r: int) -> None:
        for _ in self.sort_frames(p, r):
            pass

    @abstractmethod
    def partition(self, p: int, r: int) -> int:
        pass
