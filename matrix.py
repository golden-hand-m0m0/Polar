import numpy as np

class G_Matrix:
    def __init__(self, size):
        self.size = size
        self.F = np.array([[1, 0],
                           [1, 1]], dtype=int)

    def Generate(self):
        if self.size < 1 or not np.log2(self.size).is_integer():
            raise ValueError(
                "Die Codelänge muss eine positive Zweierpotenz sein."
            )

        matrix = np.array([[1]], dtype=int)

        while len(matrix) < self.size:
            matrix = np.kron(matrix, self.F)

        return matrix