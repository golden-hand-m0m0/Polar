import numpy as np

from matrix import G_Matrix
from encoder import build_u, encode
from chanel import bpsk, awgn, decision
from ml_decoder import ml_decoder
from sc_decoder import LLR, frozen, decode


wordlength = 8
info = np.array([3, 5, 6, 7])
message = np.array([1, 0, 1, 1])

    
G = G_Matrix(wordlength).Generate()

u = build_u(message, info, wordlength)
x = encode(u, G)
s = bpsk(x)
sigma=0.5
y = awgn(s, sigma)

estimated_x = decision(y)
estimated_message_ml = ml_decoder(y, info, wordlength, G)

print("message:          ", message)
L = LLR(y, sigma)
frozen_mask = frozen(wordlength, info)

u_hat = np.zeros(wordlength, dtype=int)
decode(L, frozen_mask, u_hat)

estimated_message_sc = u_hat[info]

print("message:             ", message)
print("u:                   ", u)
print("sent x:              ", x)
print("captured:            ", y)
print("estimated x:         ", estimated_x)
print("estimated message ML:", estimated_message_ml)
print("estimated message SC:", estimated_message_sc)
