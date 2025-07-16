import numpy as np
import matplotlib.pyplot as plt

from numpy.typing import NDArray


def qrgivens(A: NDArray) -> tuple[NDArray, NDArray]:
    m, n = A.shape
    Q = np.eye(m)
    R = A.copy().astype(np.float64)

    for j in range(n):
        for i in range(m - 1, j, -1):
            k = i - 1
            a, b = R[k, j], R[i, j]

            r = np.sqrt(a**2 + b**2)
            c, s = a / r, b / r

            R[k, :], R[i, :] = c * R[k, :] + s * R[i, :], -s * R[k, :] + c * R[i, :]
            Q[:, k], Q[:, i] = c * Q[:, k] + s * Q[:, i], -s * Q[:, k] + c * Q[:, i]

    return Q, R


if __name__ == "__main__":
    print("Test correctness")

    np.random.seed(42)
    for m, n in [(5, 3), (6, 6), (10, 8), (16, 12), (34, 34)]:
        A = np.random.randn(m, n)
        Q, R = qrgivens(A)

        assert np.allclose(Q @ R, A), "A is not equal QR !!!"
        assert np.allclose(Q @ Q.T, np.eye(Q.shape[0])), "Q is not orthogonal!!!"
        assert np.allclose(Q.T @ Q, np.eye(Q.shape[0])), "Q is not orthogonal!!!"
        assert np.allclose(np.tril(R, -1), 0), "R is not upper triangular!!!"

    print("All tests passed!")
