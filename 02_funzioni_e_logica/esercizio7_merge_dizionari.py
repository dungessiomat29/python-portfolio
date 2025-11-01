"""
Esercizio 7 (Merge dizionari con somma valori)
Dati due dizionari d1 e d2 che mappano stringhe a
numeri (es. {'a': 3, 'b':5} e {'b':2, 'c':7}), scrivi
una funzione merge_sum(d1, d2) -> dict che restituisca 
un dizionario con tutte le chiavi presenti in almeno 
uno dei due dizionari, e per ciascuna chiave sommi i 
valori (se la chiave manca in un dizionario la consideri 
come valore zero).
Esempio: 
merge_sum({'a':3, 'b':5}, {'b':2, 'c':7}) → {'a':3, 'b':7, 'c':7}.
"""

def merge_sum(d1: dict, d2: dict) -> dict:
    #casi base
    if d1 == {}:
        return d2
    if d2 == {}:
        return d1
    #inizializzo un dizionario vuoto
    dizionario = {}
    #metto le chiavi in insiemi che unisco per evitare duplicati
    for chiave in set(d1) | set(d2):
        #uso get in modo da avere una somma concreta anche se le chiiavi
        #non sono presenti in uno dei due dizionari
        dizionario[chiave] = d1.get(chiave,0) + d2.get(chiave,0)
    return dizionario

