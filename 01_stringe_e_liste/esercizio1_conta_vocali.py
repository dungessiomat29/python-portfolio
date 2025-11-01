"""
Esercizio 1 (Conta Vocali)
Scrivi una funzione
count_vowels(s: str) -> dict
che, data una stringa s, restituisca un dizionario con le vocali (a, e, i ,o ,u minuscole e maiuscole)
come chiavi e il numero di ricorrenze di ciascuna vocale in s come valori.
"""

def count_vowels(s: str) -> dict:
    #creo un dizionario che ha già le lettere come chiavi con valore assegnato 0
    dizionario = {char: 0 for char in "aeiouAEIOU"}
    for chiave in dizionario.keys():
        #ogni chiave è una vocale, perciò uso count(chiave) per ottenere le
        #occorrenze in s in modo da sovrascrivere il valore di default
        dizionario[chiave] = s.count(chiave)
    return dizionario



