
""" We have "n" ropes, in each turn "t" we join the end of one rope with another in a random way, if we join the end of
one rope with the other end of the same rope we will have a closed loop, otherwise we just simply have a larger rope.
What is the probability of finding exactly "a" closed loops after "t" number of turns have passed? """

from itertools import combinations

n: int = 18
a: int = 0  # 0 ≤ a ≤ n
t: int = 17  # 0 ≤ t ≤ n

# Define x!! = x * (x-2) * (x-4)...
def doble_factorial(x):
    producto = 1
    while x > 1:
        producto = x * producto
        x = x - 2
    return producto

# We use a property of our problem to ease the program.
if t == n:
    a = a-1
    t = t-1

# From [n-t, n-t+1,..., n-1] we choose the elements a by a, then we generate a list with all this sub-list in it.
try:
    combinaciones = combinations(list(range(n-t, n)), a)
except ValueError:
    combinaciones = []
lista = [list(i) for i in combinaciones]


# Mathematical solution for the problem.
s = 0
for i in lista:
    k = 1
    for j in range(0, a):
        k = k / i[j]
    s = s + k

numerador = s * doble_factorial(2*n - 2) * doble_factorial(2*n - 2*t - 1)
denominador = doble_factorial(2*n - 2*t - 2) * doble_factorial(2*n - 1) * 2 ** a

Probabilidad_a = numerador/denominador
print(Probabilidad_a)
