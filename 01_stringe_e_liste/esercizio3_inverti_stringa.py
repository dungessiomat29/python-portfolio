"""
Scrivi una funzione
reverse_words(sentence: str) -> str
che prende una frase (stringa), divide
in parole (usando lo spazio come separatore),
inverte l'ordine delle parole e restituisce la
frase risultante.
"""
#per semplicità, suppongo che la stringa non abbia punteggiatura da
#gestire.

def reverse_words(sentence: str) -> str:
    #utilizzo split per avere una lista in cui ogni entrata è una parola
    stringa_separata = sentence.split()
    #imposto di default una nuova stringa che ha come valore l'ultima entrata
    #di stringa_separata
    risultato = stringa_separata[-1]
    for i in range(len(stringa_separata)- 2, -1, -1):
        #scorrendo la lista al contrario, aggiungo a risultato uno spazio
        #e l'entrata della lista, che corrisponde alla parola corrente
        risultato += " " + stringa_separata[i]
    return risultato

