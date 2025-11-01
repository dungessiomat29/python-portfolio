"""
Esercizio 5 (Massimo sottoinsieme crescente)
Data una lista di interi nums, scrivi una funzione
longest_increasing_subseq(nums: list[int]) -> list[int]
che restituisce una delle sottosequenze (non necessariamente contigue)
più lunghe che è strettamente crescente.
"""

#dividiamo i compiti. La prima funzione restituisce
#l'indice in cui si trova una delle sottoliste di
#lunghezza massima in una lista

def indice_max(nested_lists: list[list[int]]) -> int:
    #costruisco una lista che contiene in posizione i, la lunghezza
    #della sottolista in posizione i di nested_lists
    lunghezze = [len(lis) for lis in nested_lists]
    #estrapolata la lunghezza massima, ricerco l'indice in cui si trova
    #in lunghezze, che corrisponderà alla sottosequenza più lunga in nested_lists
    return lunghezze.index(max(lunghezze))


#il metodo successivo trova la sottosequenza crescente più lunga che termina con
#un determinato valore
def lis_troncata(nums_troncata: list[int]) -> list[int]:
    #creo una lista per accogliere tutte le sottosequenze
    subs = []
    for i in range(len(nums_troncata)):
        #creo una lista che contiene l'elemento corrente di nums_troncata
        sub = [nums_troncata[i]]
        #se tale elemento più grande dell'elemento finale, salto un ciclo
        if nums_troncata[-1] < nums_troncata[i]:
            continue
        #appendo in sub gli elementi di nums_troncata che, di volta in volta, sono strettamente maggiori
        #del suo ultimo elemento ma strettamente minori dell'ultimo elemento in nums_troncata
        [sub.append(nums_troncata[j]) for j in range(len(nums_troncata)) if j > i and sub[-1] < nums_troncata[j] < nums_troncata[-1]]
        #appendo l'ultimo elemento in sub (faccio un controllo perché al ciclo finale potrei ritrovarmi con l'elemento finale due volte)
        if nums_troncata[-1] not in sub:
            sub.append(nums_troncata[-1])
        #metto sub in subs
        subs.append(sub)
        #richiamo indice_max su subs in modo da restituire la sub più lunga
    return subs[indice_max(subs)]

def longest_increasing_subseq(nums: list[int]) -> list[int]:
    #creo una lista per accogliere di volta in volta le LIS che terminano con un determinato valore
    sottosequenze = []
    for i in range(len(nums)):
        #creo una lista sottosequenza che non è altro che una sottosequenza di nums troncata. Richiamo su die essa lis_troncata per poi
        #appendere il risultato a sottosequenze. Infine richiamo indice_max per trovare la LIS più lunga
        sottosequenza = [nums[j] for j in range(len(nums)) if j <= i]
        sottosequenze.append(lis_troncata(sottosequenza))
    return sottosequenze[indice_max(sottosequenze)]



        
