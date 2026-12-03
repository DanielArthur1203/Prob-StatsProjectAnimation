import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from sort_base import Sort

class Animation():
    def __init__(self, window_name: str, sort: Sort) -> None:
        self.sort = sort
        self.fig, self.ax = plt.subplots()
        self.ax.set_title(window_name)
        self.bar_rectangles = self.ax.bar(range(len(sort.arr)), sort.arr, align="edge", color="skyblue")
        self.ax.set_xlim(0, len(sort.arr))
        self.ax.set_ylim(0, int(len(sort.arr) * 1.1))
        self.ops_text = self.ax.text(0.02, 0.95, "", transform=self.ax.transAxes)

        self.anim = FuncAnimation(
            self.fig,
            func=self.update_fig,
            fargs=(self.bar_rectangles,),
            frames=sort.sort_frames(0, len(sort.arr) - 1),
            interval=30,
            repeat=False,
            cache_frame_data=False,
            blit=self.fig.canvas.supports_blit,
        )

    def update_fig(self, frame_data, rects):
        arr, active_indices = frame_data
        active_indices = set(active_indices)
        for idx, (rect, val) in enumerate(zip(rects, arr)):
            rect.set_height(val)
            if idx in active_indices:
                rect.set_color("crimson")
            else:
                rect.set_color("skyblue")
        self.ops_text.set_text(
            f"Comparisons: {self.sort.comparisons} | "
            f"Swaps: {self.sort.swaps} | "
            f"Total operations: {self.sort.total_operations}"
        )
        return (*rects, self.ops_text)
    