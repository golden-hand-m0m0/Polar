import numpy as np

# Legt die Nachricht in die info-Fächer, alle anderen bleiben 0
# Eingabe:  message = K Nachrichtenbits, info = K Positionen, wordlength = N
# Ausgabe:  u = Array aus N Bits
def build_u(message, info, wordlength):
    u = np.zeros(wordlength, dtype=int)
    u[info] = message
    return u



# Codiert einen Bitvektor mit dem Polar-Encoder: x = u · G mod 2.
# Eingabe:  inputvalues = Array aus 0/1, Länge Zweierpotenz
# Ausgabe:  polarvalues = Codewort x, Array aus 0/1, gleiche Länge
def encode(u, G):
    return (u @ G) % 2
