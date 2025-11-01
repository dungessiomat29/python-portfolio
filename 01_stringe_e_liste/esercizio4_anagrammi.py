"""
Esercizio 4 (Controllo anagrammi)
Scrivi una funzione
is_anagram(s1: str, s2: str) -> bool
che controlla se s1 e s2 sono anagrammi
(cioé se contengono le stesse lettere,
indipendentemente dall'ordine). Ignora
spazi e differenze tra maiuscole/minuscole
"""

def is_anagram(s1: str, s2: str) -> bool:
    #creo nuove stringhe per voidare eventuali diversità su spazi e maiuscole
    #o minuscole.
    new_s1 = (s1.lower()).replace(" ","")
    new_s2 = (s2.lower()).replace(" ","")
    #creo delle liste per controllare più facilmente i caratteri singoli
    l1 = list(new_s1)
    l2 = list(new_s2)
    for i in range(len(l1)):
        lettera = l1[i]
        #Ogni volta che trovo una lettera comune, la cancello dalle liste
        #per evitare casi come "aab" e "bba" in cui un semplice controllo
        #di lunghezza e compresenza non basterebbe
        if lettera in l2:
            l1[i] = ""
            l2[l2.index(lettera)] = ""
        else:
            return False
    return all(x == "" for x in l1) and all(x == "" for x in l2)
