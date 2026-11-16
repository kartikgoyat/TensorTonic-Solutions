import numpy as np

def matrix_transpose(A):

    m,n = len(A),len(A[0])
    a = np.zeros((n, m))
    for i in range(m):
        for j in range(n):
            a[j][i] = A[i][j]
    return a
    """
    Returns the transposed matrix as a NumPy array.
    """

