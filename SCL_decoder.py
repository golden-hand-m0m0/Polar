
import numpy as np
from matrix import G_Matrix
from simplified_SC_decoder import decode_SSC


# Gleichung 11b im Paper LLR-based SCL Decoding of Polar Codes
def new_path_metric(path_metric, guess, llr):
    return path_metric + np.log(1+np.exp(-(1-2*guess)*llr))

def decode_SCL(L, frozen, u_hat, listsize, offset=0):
    active_paths = [0]

    path_metrics = np.full(listsize, np.inf)
    path_metrics[0] = 0.0

    u_hat_paths = np.zeros(
        (listsize, len(u_hat)), dtype=int
    )
    u_hat_paths[0] = u_hat.copy()


