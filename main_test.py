import numpy as np

from matrix import G_Matrix
from encoder import build_u, encode
from chanel import bpsk, awgn
from sc_decoder import LLR, frozen, decode_SC
from simplified_SC_decoder import decode_SSC
from Battacharyya import battacharyya
from SCL_decoder import decode_SCL

wordlength = 2**10
K = 717
Design_SNR_dB = -1.529
EbN0_dB = 4
listsize = 4 
info = battacharyya(wordlength, K, Design_SNR_dB)
message = np.random.randint(0, 2, size=K)


G = G_Matrix(wordlength).Generate()
u = build_u(message, info, wordlength)
x = encode(u, G)


R = K / wordlength
sigma = np.sqrt(1 / (2 * R * 10**(EbN0_dB / 10)))

s = bpsk(x)
y = awgn(s, sigma)


L = LLR(y, sigma)
frozen_mask = frozen(wordlength, info)


u_hat_sc = np.zeros(wordlength, dtype=int)
u_hat_ssc = np.zeros(wordlength, dtype=int)
u_hat_scl = np.zeros(wordlength,dtype=int)

decode_SC(L, frozen_mask, u_hat_sc)
decode_SSC(L, frozen_mask, u_hat_ssc)
decode_SCL(L,frozen_mask,u_hat_scl,listsize)

estimated_message_sc = u_hat_sc[info]
estimated_message_ssc = u_hat_ssc[info]
estimated_message_scl = u_hat_scl[info]

#print("message:             ", message)
print("u:                   ", u)
print("sent x:              ", x)
print("estimated message SC:", estimated_message_sc)
print("estimated message SSC:", estimated_message_ssc)
print("estimated message SCL:", estimated_message_scl)


delta = 0
for i in range (len(estimated_message_sc)):
    if estimated_message_sc[i]!=estimated_message_scl[i]:
        delta+=1
print("So viele Unterschiede zwischen SCL und SC:",delta)

