import numpy as np
from itertools import product

from encoder import build_u
from channel import bpsk

# Der Ml_decoder sucht die passende Nachricht, die die größte Korrelation hat
def ml_decoder(y, info, wordlength, G):
    K = len(info)
    candidates = product([0, 1], repeat=K)

    best_message = None
    best_corr = -np.inf

    for bits in candidates:
        message = np.array(bits, dtype=int)
        u = build_u(message, info, wordlength)

        x = (u @ G) % 2
        corr = np.sum(y * bpsk(x))

        if corr > best_corr:
            best_corr = corr
            best_message = message

    return best_message