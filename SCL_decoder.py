import numpy as np
from matrix import G_Matrix
from simplified_SC_decoder import D_minus, D_plus


def new_path_metric(path_metric, guess, llr):
    """
    Berechnet die neue Bewertung eines Pfades.

    path_metric: Bisherige Bewertung des Pfades
    guess:       Neue Bitentscheidung, 0/1 
    llr:         LLR des aktuellen Bits für diesen Pfad

    Rückgabe: Bisherige Metrik plus Kosten der neuen Entscheidung
    """

    return path_metric + np.log(
        1 + np.exp(-(1 - 2 * guess) * llr)
    )


def bit_llr(L, decisions, i):
    """
    Berechnet die LLR von einem u 

    L:         LLRs am aktuellen Knoten des Decoderbaums
    decisions: Bisherige u-Bitentscheidungen dieses Pfades,
               eingeschränkt auf den aktuellen Teilbaum
    i:         Gesuchte Bitposition innerhalb dieses Teilbaums
    Rückgabe: eine LLR
    """

    # Anzahl der Bits im aktuellen Teilbaum.
    N = len(L)

    # Am Blatt angekommen
    if N == 1:
        return float(L[0])

    # Größe einer Hälfte des aktuellen Teilbaums
    half = N // 2


    a = L[:half]
    b = L[half:]

    # Liegt das gesuchte Bit in der linken Hälfte?
    if i < half:

        # LLRs für den linken Kindknoten berechnen.
        L_links = D_minus(a, b)

        # Im linken Teilbaum weitersuchen.
        return bit_llr(L_links, decisions[:half], i)

    # Ab hier liegt das gesuchte Bit im rechten Teilbaum.
    # Alle linken u-Bits wurden zu diesem Zeitpunkt bereits entschieden.

    G = G_Matrix(half).Generate()

    # Linke u-Bitentscheidungen in die für D_plus benötigten
    # kombinierten Bits umrechnen: die sogenannten Partial Sums.
    bits_links = (decisions[:half] @ G) % 2

    # Rechte LLRs mithilfe der linken Entscheidungen berechnen.
    L_rechts = D_plus(a, b, bits_links)

    # Im rechten Teilbaum weitersuchen.
    # Dort beginnt die lokale Positionszählung wieder bei 0.
    return bit_llr(
        L_rechts,
        decisions[half:],
        i - half
    )


def decode_SCL(L, frozen, u_hat, listsize):
    """
    L:        Array der Kanal-LLRs, Länge N.
    frozen:   1 = Frozen Bit mit vorgegebenem Wert 0.
    u_hat: Dieses Array wird am Ende mit dem besten Pfad überschrieben.
    listsize: Maximale Anzahl gleichzeitig gespeicherter Pfade.
    Rückgabe: Alle N geschätzten u-Bits des besten Pfades,
              einschließlich der Frozen Bits
    """

    # Liste der momentan aktiven Pfadnummern.
    # Anfangs existiert nur ein Pfad mit Nummer 0.
    active_paths = [0]

    # Eine Bewertung pro möglichem Pfad.
    # Unbenutzte Speicherplätze erhalten zunächst unendlich.
    path_metrics = np.full(listsize, np.inf)

    # Der anfängliche Pfad hat noch keine Entscheidungen getroffen
    # und deshalb die Startmetrik 0.
    path_metrics[0] = 0.0

    # Matrix zum Speichern der Bitentscheidungen:
    # Zeile = Pfadnummer, Spalte = Bitposition.
    u_hat_paths = np.zeros(
        (listsize, len(u_hat)), dtype=int
    )

    # Anfangszustand des ersten Pfades übernehmen.
    # Noch nicht bearbeitete Stellen sind noch keine Entscheidungen.
    u_hat_paths[0] = u_hat.copy()

    # i ist die aktuell zu decodierende Bitposition.
    for i in range(len(L)):

        # Neue Kandidaten für diese Bitposition sammeln.
        # Jeder Eintrag wird ein Paar aus (Metrik, Bitarray).
        candidates = []

        # j ist die Nummer eines momentan aktiven Pfades.
        for j in active_paths:

            # LLR für Bit i unter den bisherigen Entscheidungen
            # des Pfades j berechnen.
            llr = bit_llr(L, u_hat_paths[j], i)

            # Frozen Bit: Nur die Entscheidung 0 ist erlaubt.
            if frozen[i] == 1:
                u_hat_paths[j, i] = 0

                # Auch ein Frozen Bit verändert die Pfadmetrik.
                path_metrics[j] = new_path_metric(
                    path_metrics[j], 0, llr
                )

                # Metrik und eine unabhängige Kopie des Pfades speichern.
                candidates.append(
                    (path_metrics[j], u_hat_paths[j].copy())
                )

            # Informationsbit: Beide Entscheidungen untersuchen.
            else:

                # Bewertung, wenn wir an diesen Pfad eine 0 anhängen.
                metric_0 = new_path_metric(
                    path_metrics[j], 0, llr
                )

                # Bewertung, wenn wir eine 1 anhängen.
                metric_1 = new_path_metric(
                    path_metrics[j], 1, llr
                )

                # Zwei unabhängige Kopien der bisherigen Entscheidungen.
                path_0 = u_hat_paths[j].copy()
                path_1 = u_hat_paths[j].copy()

                # Die Kopien unterscheiden sich beim aktuellen Bit.
                path_0[i] = 0
                path_1[i] = 1

                # Beide Möglichkeiten mit ihrer Bewertung sammeln.
                candidates.append((metric_0, path_0))
                candidates.append((metric_1, path_1))

        # Alle Kandidaten aufsteigend nach ihrer Metrik sortieren.
        # candidate[0] ist die Metrik des jeweiligen Kandidaten.
        candidates.sort(key=lambda candidate: candidate[0])

        # Höchstens listsize Kandidaten behalten.
        survivors = candidates[:listsize]

        # Ausgewählte Kandidaten zurück in die Speicherarrays schreiben.
        # index:     Neue Pfadnummer, beginnend bei 0.
        # metric:    Bewertung des ausgewählten Pfades.
        # decisions: Zugehöriges Array der Bitentscheidungen.
        for index, (metric, decisions) in enumerate(survivors):
            path_metrics[index] = metric
            u_hat_paths[index] = decisions

        # Die ausgewählten Pfade haben jetzt die Nummern
        # 0 bis Anzahl_der_ausgewählten_Pfade - 1.
        active_paths = list(range(len(survivors)))

    # Nach dem letzten Bit ist Pfad 0 der beste,
    # weil die Kandidaten nach aufsteigender Metrik sortiert wurden.
    u_hat[:] = u_hat_paths[0]

    # Unabhängige Kopie des vollständigen Ergebnisses zurückgeben.
    return u_hat.copy()

