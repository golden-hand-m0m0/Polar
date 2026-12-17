
import numpy as np

# BPSK: wandelt Bits in Spannungen um, 0 -> +1, 1 -> -1
# Eingabe:  x = Array aus 0/1
# Ausgabe:  s = Array aus +1/-1
def bpsk(x):
    s = 1 - 2 * x
    return s

# Addiert Gauß-Rauschen, um den Kanal zu simulieren.
# Eingabe:  s = Array aus +1/-1, sigma = Rauschstärke
# Ausgabe:  y = verrauschte Werte
def awgn(s, sigma):
    rng = np.random.default_rng()
    noise = rng.normal(0, sigma, size=len(s))
    y = s + noise
    return y


# Harte Entscheidung (bitweise): Wert negativ -> 1, sonst -> 0
# Eingabe:  y = verrauschte Werte
# Ausgabe:  bits = Array aus 0/1
def decision(y):
    return (np.asarray(y) < 0).astype(int)
