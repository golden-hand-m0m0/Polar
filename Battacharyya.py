import numpy as np

#Hier für BPSK, also E_S = 1
def battacharyya(wordlength, K,Design_SNR):
    #Alle Parameter definieren
    E_S= 1
    R=K/wordlength
    SNR= 10**(Design_SNR/10)
    N_0 = E_S/SNR
    sigma=(N_0/2)**0.5
    Z_0= np.exp(-1/(2*sigma**2))
    Z = np.array([Z_0])
    Rep = int(np.log2(wordlength))

    for i in range(Rep):
        Z_neu = np.empty(2 * len(Z))

        # Aus jedem bisherigen Wert entstehen zwei neue Werte
        Z_neu[0::2] = 2 * Z - Z**2
        Z_neu[1::2] = Z**2

        Z = Z_neu
    positionen = np.argsort(Z)[:K]
    return positionen
