
"""
Esercizio 6 (Conta parole in un testo)
Scrivi una funzione word_count(text: str) -> dict[str,int]
che prenda un testo (stringa), lo divida in parole
(usa spazi e punteggiatura come separatori, ad esempio con 
split() e rimozione punteggiatura o usa approccio manuale),
e restituisca un dizionario con ciascuna parola 
(in minuscolo) come chiave e il numero di occorrenze come
valore.
Poi, scrivi una seconda funzione che dato questo 
dizionario restituisca la parola più frequente e 
quante volte compare.
"""

def word_count(text: str) -> dict[str,int]:
    #caso base
    if text == "":
        return {}
    #tolgo tutta la punteggiatura
    for elemento in text:
        if elemento in ".,;:!?":
            text = text.replace(elemento,"")
    #rendo il testo tutto minuscolo
    text1 = text.lower()
    #splitto il testo mettendo le parole in una lista
    parole = text1.split()
    #creo il dizionario con dictionary comprehension usando le elntrate di parole come chiavi e count() per le occorrenze
    dizionario = {parola: parole.count(parola) for parola in parole}
    return dizionario

def most_frequent_word(dizionario: dict) -> str:
    #caso base
    if dizionario == {}:
        return "Non abbiamo una frase!"
    #creo una lista con le frequenze di ogni parola
    frequenze = [dizionario[parola] for parola in dizionario.keys()]
    #estrapolo la frequenza massima
    frequenzaMax = max(frequenze)
    #controllo se la frequenza massima appare più volte. Nel caso dico le parole più frequenti
    if frequenze.count(frequenzaMax) > 1:
        #creo una lista con le parole più frequenti
        paroleMax = [parola for parola in dizionario.keys() if dizionario[parola] == frequenzaMax]
        #inizializzo una stringa vuota e poi uso join per aggiungere virgole e parole
        paroleinParoleMax = ""
        paroleinParoleMax = ", ".join(paroleMax)
        return f"Le parole più frequenti sono {paroleinParoleMax} con {frequenzaMax} ripetizioni."
    #ritorno la parola più frequente
    for parola in dizionario.keys(): 
        if dizionario[parola] == frequenzaMax:
            return f"La parola più frequente è {parola}, con {frequenzaMax} ripetizioni."

