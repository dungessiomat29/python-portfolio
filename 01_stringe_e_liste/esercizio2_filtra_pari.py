"""
Esercizio 2 (Filtra numeri pari)
Scrivi una funzione
filter_evens(nums: list[int]) -> list[int]
che prende in input una lista di numeri interi e restituisce
una nuova lista contenente solo quelli pari (nell'ordine originario).
_bonus_ gestisci anche i valori non interi: ignora quelli che non
sono numeri interi, oppure segnala un errore.
"""

def filter_evens(nums: list[int]) -> list[int]:
    #all() restituisce True se tutte le entrate dell'iterabile sono True.
    #con il not davanti mi assicuro di entrare nell'if se e solo se NON
    #tutte le entrate di nums sono interi. Nel caso sollevo un'eccezione.
    if not all(isinstance(n, int) for n in nums):
        raise ValueError("Sono presenti valori non consentiti.")
    #creo even_nums usando la list comprehension con la condizione di
    #divisibilità per 2.
    even_nums = [num for num in nums if num % 2 == 0]
    return even_nums

