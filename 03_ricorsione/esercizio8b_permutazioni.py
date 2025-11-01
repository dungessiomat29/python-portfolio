"""
Esercizio 8 (Permutazioni)
Scrivi una funzione
def permutations(s: str) -> list[str]
che data una stringa s, restituisca tutte le permutazioni dei suoi
caratteri, senza usare librerie esterne.
"""
def permutations(s: str) -> list[str]:
    #gestisco i casi base (stringa vuota o stringa con un solo carattere)
    if s == "" or len(s) == 1:
        return [s]
    risultato = []
    #creo una stringa provvisoria dove di volta in volta escludo l'elemento i
    #lancio permutations sulla stringa provvisoria e aggiungo i risultati
    #all'elemento escluso in precedenza, così ottengo tutte le permutazioni
    #che iniziano per s[i]
    for i in range(len(s)):
        lProvvisoria = s[:i] + s[i+1:]
        permFissata = [s[i] + l for l in permutations(lProvvisoria)]
        risultato += permFissata
    #bonus, elimino le permutazioni ripetute.
    risultato = set(risultato)
    return list(risultato)
