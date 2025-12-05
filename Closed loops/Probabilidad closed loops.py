# We have "n" ropes, in each turn we join the end of one rope with another in a random way, if we join the
# end of a rope with itself we will have a closed loop, otherwise we just simply have a larger rope.
# What is the probability of finding exactly "a" closed loops (when we have finished all the possible turns)?

from itertools import combinations

n: int = 21
a: int = 1  # 1 ≤ a ≤ n


# Define x!! = x * (x-2) * (x-4)...
def doble_factorial(x):
    producto = 1
    while x > 1:
        producto = x * producto
        x = x - 2
    return producto


# From [1, 2, 3,..., n-1] we choose the elements (a-1) by (a-1), then we generate a tuple with all this sub-tuples in it.
combinaciones = combinations(list(range(1, n)), a - 1)

print(combinaciones)


# Mathematical solution for the problem.
s = 0
for i in combinaciones:
    k = 1
    for j in range(0, a - 1):
        k = k / i[j]
    s = s + k

probabilidad = s * doble_factorial(2 * n - 2) / doble_factorial(2 * n - 1) / 2 ** (a - 1)

print(probabilidad)
