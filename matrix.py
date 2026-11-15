import numpy as np


class G_Matrix:
    def __init__(self, size):
        self.F = np.array([[1, 0],
                           [1, 1]])
        self.matrix = self.F.copy()
        self.size = size

    def Generate(self):
        if self.size < 2 or not np.log2(self.size).is_integer():
                raise ValueError("Die Codelänge muss eine Zweierpotenz und mindestens 2 sein.")
        while len(self.matrix) < self.size:
            self.matrix = np.kron(self.matrix, self.F)
        return self.matrix

    