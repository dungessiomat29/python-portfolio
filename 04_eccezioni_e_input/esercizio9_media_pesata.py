"""
Esercizio 9 - Calcola voto pesato
Scrivi una funzione:
def weighted_average(grades: list[float], weights: list[float]) -> float:
che riceve due liste:
• grades: i voti di uno studente,
• weights: i rispettivi pesi (che sommano idealmente a 1, ma non è obbligatorio).
La funzione deve restituire la media pesata.
Esempio:
weighted_average([28, 30, 26], [0.3, 0.4, 0.31]) → 28.8
Se la somma dei pesi non è 1, normalizzala automaticamente.
Se le due liste non hanno la stessa lunghezza, solleva un'eccezione personalizzata.
"""

#creo una sottoclasse di Exception da cui far derivare poi le sottoclassi specifiche
class ExerciseError(Exception):
    pass

#Classe errore non corrispondenza; non abbastanza pesi rispetto ai voti
class LessWeightsError(ExerciseError):
    def __init__(self, grades, weights):
        self.grades = grades
        self.weights = weights
        super().__init__("Mancano dei pesi. Impossibile calcolare la media pesata.")

#classe errore non corrispondenza; non abbastanza voti rispetto ai pesi
class LessVotesError(ExerciseError):
    def __init__(self, grades, weights):
        self.grades = grades
        self.weights = weights
        super().__init__("Mancano dei voti. Impossibile calcolare la meda pesata.")


#la funzione principale
def weighted_average(grades: list[float], weights: list[float]) -> float:
    #sollevo LessVotesError se si verifica il caso specifico
    if len(grades) < len(weights):
        raise LessVotesError(grades, weights)
    #sollevo LessWeightError se si verifica il caso specificato
    if len(grades) > len(weights):
        raise LessWeightsError(grades, weights)
    #sollevo ValueError se almeno un voto non è valido
    if not all([(0 < voto <= 30) for voto in grades]):
        raise ValueError
    #sollevo ValueError se almeno un peso è non valido
    if not all([(peso >= 0) for peso in weights]):
        raise ValueError
    
    somma_pesi = 0
    #controllo che i pesi siano normalizzati
    for i in range(len(weights)):
        somma_pesi += weights[i]
    #se non lo sono, divido ogni peso per la "norma"
    if somma_pesi != 1:
        pesi_normalizzati = [weights[i] / somma_pesi for i in range(len(weights))]
    #se lo sono, utilizzo weights
    else:
        pesi_normalizzati = weights
    
    risultato = 0
    #faccio la media pesata
    for i in range(len(grades)):
        risultato += grades[i] * pesi_normalizzati[i]

    return risultato

#mini interfaccia da app-terminale:
def main():
    weights = []
    grades = []

    #inizio un while per chiedere all'utente di digitare i dati
    while True:
        #l'utente può inserire i dati, quando ha finito può digitare la condizione d'uscita specificata.
        try:
            voto = input("Insersci un voto in trentesimi. Digita \"Finito\" se vuoi fermarti: ")       
            if voto == "Finito":
                break
            voto = float(voto)
            grades.append(voto)
        except ValueError:
            print("Errore. Solo voti in trentesimi.")
    #faccio lo stesso per i pesi
    while True:
        try:
            peso = input("Inserisci un peso strettamente positivo. Digita \"Finito\" se vuoi fermarti: ")
            if peso == "Finito":
                break
            peso = float(peso)
            weights.append(peso)
        except ValueError:
            print("Errore. Solo pesi strettamente positivi.")
    #provo ad eseguire il programm, se ci sono problemi nei dati inseriti, verranno sollevate le eccezioni personalizzate
    try:
        media_pesata = weighted_average(grades, weights)
    except LessVotesError as e:
        print("Errore. ", e)
    except LessWeightsError as e:
        print("Errore. ", e)
    except ValueError:
        print("Errore. Uno dei voti non è in trentesimi o uno dei pesi è 0 o negativo.")
    #se non ho alcun problema, il programma restituisce la media pesata
    else:
        print(f"La media pesata è {media_pesata:.2f}.")

#il programma si avvia solo se è lanciato dal suo file principale, altrimenti eredito solo i metodi e le classi.
if __name__ == "__main__":
    main()
