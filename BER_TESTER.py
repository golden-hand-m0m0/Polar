import numpy as np

from matrix import G_Matrix
from encoder import build_u, encode
from channel import bpsk, awgn, decision
from ml_decoder import ml_decoder
from sc_decoder import LLR, frozen, decode_SC
from Battacharyya import battacharyya
from SCL_decoder import decode_SCL

trials=1000
number = 0 
number_scl = 0 

for i in range (trials) :

    wordlength = 2**10
    K= 717
    listsize = 4
    Design_SNR_dB=-1.529
    info = battacharyya(wordlength,K,Design_SNR_dB)
    message = np.random.randint(0, 2, size=K)



    
    G = G_Matrix(wordlength).Generate()

    EbN0_dB = 0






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

  #  u_hat = np.zeros(wordlength, dtype=int)
    u_hat_scl = np.zeros(wordlength, dtype=int)
    #decode_SC(L, frozen_mask, u_hat)
    decode_SCL(L,frozen_mask,u_hat_scl,listsize)

   # estimated_message_sc = u_hat[info]
    estimated_message_scl= u_hat_scl[info]


   # print("message:             ", message)
    #print("u:                   ", u)
   # print("sent x:              ", x)
   # print("estimated message SC:", estimated_message_sc)

  

  #  bit_errors_sc = np.count_nonzero(message != estimated_message_sc)
   # number = number+bit_errors_sc

    bit_errors_scl= np.count_nonzero(message != estimated_message_scl)
    number_scl= number_scl+bit_errors_scl


#SC_Bitfehler = number/(K*trials)
SCL_Bitfehler = number_scl/(K*trials)
print(number)
print(K*trials)
#print(f"{SC_Bitfehler:.8f}")
print(f"{SCL_Bitfehler:.8f}")