import numpy as np

def gaussian_elimination(A, b):
    """
    Solves the system Ax = b using Gaussian Elimination with partial pivoting.
    
    :param A: Coefficient matrix
    :param b: Right-hand side vector
    :return: Solution vector x
    """
    Ab = np.concatenate((A, b.reshape(-1, 1)), axis=1)
    n = Ab.shape[0]
    result = np.zeros(n)
    for col in range(n):
        pivot = col + np.argmax(np.abs(Ab[col:, col]))
        Ab[[col, pivot]] = Ab[[pivot, col]]

        for target_row in range(col + 1, n):
            factor = Ab[target_row, col] / Ab[col, col]
            Ab[target_row] = Ab[target_row] - factor * Ab[col]



    for i in range(n - 1, -1, -1):
        kalan = Ab[i, -1]

        for j in range(i + 1, n):
            kalan -= Ab[i, j] * result[j]

        result[i] = kalan / Ab[i, i]
    return result
