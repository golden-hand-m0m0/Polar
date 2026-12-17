
import numpy as np
from matrix import G_Matrix


from channel import awgn
#Bestimmt die Loglikelihoodratio von jedem Ausgang
def LLR(y, sigma):
    L = 2 * y / sigma**2
    return L

#Gibt an, welche Werte frozen sind und in welchen die Nachrichten liegen
def frozen(wordlength, info):
    frozen = np.ones(wordlength, dtype=int)
    frozen[info] = 0
    return frozen

#D_minus Funktion für schlecht polarisierte Kanäle, aber atanh nummerisch schlecht
"""def D_minus(a, b):
    return 2 * np.atanh(
        np.tanh(a / 2) * np.tanh(b / 2)
    )
"""
def D_minus(a, b):
    return np.sign(a) * np.sign(b) * np.minimum(np.abs(a), np.abs(b))



#Funktion für die gut polarisierten Kanäle
def D_plus(a, b, guess):
    return (-1) ** np.asarray(guess) * a + b


#Grundbaustein der Rekursion: Entweder Bit ist frozen, dann ist û automatisch 0 oder anhand der Loglikelihood schätzen
def decode_SSC(L, frozen, u_hat, offset=0):
    N = len(L)

    # Rate zero: Alle Eingabebits sind frozen
    if np.all(frozen == 1):
        u_hat[offset:offset + N] = 0
        return np.zeros(N, dtype=int)
      # Rate one: Alle Eingabebits sind Informationsbits
    if np.all(frozen == 0):
        polarpair = (np.asarray(L) < 0).astype(int)

        G = G_Matrix(N).Generate()
        u_hat[offset:offset + N] = (polarpair @ G) % 2

        return polarpair
    #hier für gemischte Knoten
    else:
        half = N // 2

        a = L[:half]
        b = L[half:]

        # Linker Baum
        L_links = D_minus(a, b)
        bits_links = decode_SSC(L_links, frozen[:half],u_hat, offset)

        # Rechter Baum
        L_rechts = D_plus(a, b, bits_links)
        bits_rechts = decode_SSC(L_rechts, frozen[half:],u_hat, offset+N//2)
        xor = (np.array(bits_links) + np.array(bits_rechts)) % 2
        polarpair = np.concatenate((xor, bits_rechts))
        return polarpair


