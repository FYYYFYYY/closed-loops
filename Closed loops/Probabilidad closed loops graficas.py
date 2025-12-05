# We have "n" ropes, in each turn we join the end of one rope with another in a random way, if we join the
# end of a rope with itself we will have a closed loop, otherwise we just simply have a larger rope.
# What is the probability of finding exactly "a" closed loops (when we have finished all the possible turns)?

# This program represents in a graph the number of closed loops and their probability depending on the
# initial number of ropes "n".

from itertools import combinations
import matplotlib.pyplot as plt
import numpy as np

n: int = 25  # Para n > 20 tarda bastante


# Define x!! = x * (x-2) * (x-4)...
def doble_factorial(x):
    producto = 1
    while x > 1:
        producto = x * producto
        x = x - 2
    return producto


# Mathematical solution for each problem, from a = 1 to a = n.
probabilidad = np.zeros(n)
for a in range(1, n + 1):
    combinaciones = combinations(list(range(1, n)), a - 1)

    s = 0
    for i in combinaciones:
        k = 1
        for j in range(0, a - 1):
            k = k / i[j]
        s = s + k

    probabilidad[a - 1] = s * doble_factorial(2 * n - 2) / doble_factorial(2 * n - 1) / 2 ** (a - 1)

plt.scatter(list(range(1, n + 1)), probabilidad)
plt.title("N = " + str(n))
plt.xlabel("Numero exacto de circuitos cerrados")
plt.ylabel("Probabilidad")
plt.show()


