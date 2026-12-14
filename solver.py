
from scipy.optimize import linprog

def resolver_modelo():

    c = [-5, -4]

    A = [
        [1, 1],
        [2, 1]
    ]

    b = [5, 8]

    resultado = linprog(
        c,
        A_ub=A,
        b_ub=b,
        bounds=[(0, None), (0, None)],
        method="highs"
    )

    return resultado
