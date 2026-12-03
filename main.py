from quicksort import Quicksort
from randomized_quicksort import RandomizedQuickSort
import random
import matplotlib.pyplot as plt
from plot_window import Animation
from monte_carlo import plot_monte_carlo

N = 50
data = list(range(1, N + 1))
random.shuffle(data) 
quick = Quicksort(data)

d2 = data[::]
rand = RandomizedQuickSort(d2)

#Only do one or else they will lag
anim1 = Animation("Non Randomized Quicksort", quick)
anim2 = Animation("Randomized Quicksort", rand)
plot_monte_carlo()

plt.show()