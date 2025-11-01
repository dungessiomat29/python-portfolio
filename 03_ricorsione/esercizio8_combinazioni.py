"""
Esercizio 8 (Genera combinazioni senza libreria)
Scrivi una funzione combinations(iterable, k) che, dato un
iterabile (es. lista) e un numero k, restituisca 
(come lista di tuple) tutte le possibili combinazioni 
(senza ripetizioni e senza tener conto dell’ordine) di 
lunghezza k.
Non usare la libreria itertools.combinations; implementala 
“da zero” con ricorsione o backtracking.
Esempio: 
combinations([1,2,3,4], 2) → [(1,2), (1,3), (1,4), (2,3), (2,4), (3,4)].
"""

def combinations(iterable, k):
    #controlli preliminari:
    #controllo se è possibile estrapolare una combinazione, in
    #caso contrario ritorno una lista vuota.
    #controllo poi se k è non nullo. Nel caso in cui sia nullo, ritorno
    #una lista con la combinazione vuota.
    if len(iterable) < k:
        return []
    if k == 0:
        return [()]
    #salvo il primo elemento, da lì faccio la ricorsione sul resto della
    #sottosequenza diminuendo la lunghezza della combinazione di 1.
    #questo mi permette di costruire tutte le combinazioni che iniziano con
    #il primo elemento. Mi fermerò quando k = 0.
    #con il resto della sottosequenza cercherò le combinazioni di ordine k,
    #con la ricorsione potrò così cercare tutte le combinazioni di ordine k
    #che iniziano con gli altri elementi. Mi fermerò quando non è possibile
    #estrapolarne (sottosequenza troppo corta) oppure ho raggiunto la lunghezza
    #desiderata. Metto insieme i risultati.
    primo = iterable[0]
    resto = iterable[1: ]
    con_primo = [(primo, ) + elemento for elemento in combinations(resto, k-1)]
    senza_primo = combinations(resto, k)
    return con_primo + senza_primo

