import numpy as np

from matrix import G_Matrix
from encoder import build_u, encode
from chanel import bpsk, awgn, decision
from ml_decoder import ml_decoder
from sc_decoder import LLR, frozen, decode_SC
from Battacharyya import battacharyya
from simplified_SC_decoder import LLR, frozen, decode_SSC


trials=100
number = 0 

for i in range (trials) :

    wordlength = 2**10
    K= 717
    Design_SNR_dB=-1.529
    info = battacharyya(wordlength,K,Design_SNR_dB)
    message = np.random.randint(0, 2, size=K)



    
    G = G_Matrix(wordlength).Generate()

    EbN0_dB = 5.2







    R = K / wordlength
    sigma = np.sqrt(1 / (2 * R * 10**(EbN0_dB / 10)))

    u = build_u(message, info, wordlength)
    x = encode(u, G)
    s = bpsk(x)
    y = awgn(s, sigma)

    estimated_x = decision(y)


    print("message:          ", message)    
    L = LLR(y, sigma)
    frozen_mask = frozen(wordlength, info)

    u_hat = np.zeros(wordlength, dtype=int)
    decode_SC(L, frozen_mask, u_hat)


    estimated_message_ml = ml_decoder(y, info, wordlength, G)
    estimated_message_sc = u_hat[info]
    estimated_message_SSC = u_hat[info]



    print("message:             ", message)
    print("u:                   ", u)
    print("sent x:              ", x)
    print("captured:            ", y)
    print("estimated x:         ", estimated_x)
    print("estimated message ML:", estimated_message_ml)
    print("estimated message SC:", estimated_message_sc)
    

  

    bit_errors_sc = np.count_nonzero(message != estimated_message_sc)
    number = number+bit_errors_sc
    
SC_Bitfehler = number/(K*trials)
print(number)
print(K*trials)
print(f"{SC_Bitfehler:.8f}")

