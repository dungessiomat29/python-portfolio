"""
10. Sistema di prenotazione con cancellazioni
Immagina una semplice applicazione (solo in codice) che gestisca 
prenotazioni per posti numerati. Scrivi una classe BookingSystem 
con i seguenti comportamenti:
    •   Si inizializza con un numero fisso di posti (es. N = 100).
    •   Ha un metodo book(name: str) -> int | None che prenota un 
    posto per la persona con quel nome, restituendo il numero di 
    posto assegnato (da 1 a N), oppure None se non ci sono posti 
    liberi.
    •   Ha un metodo cancel(name: str) -> bool che annulla la 
    prenotazione per quella persona, restituendo True se la 
    cancellazione è avvenuta con successo, False se quella 
    persona non aveva prenotato.
    •   Ha un metodo status() -> dict[int, str | None] che 
    restituisce un dizionario che mappa i numeri di posto (1..N) 
    al nome della persona che lo occupa (o None se libero).
    •   Garantire che non vengano assegnati due volte lo stesso 
    posto.
    •   Opzionale (aggiuntivo): miglioralo per supportare 
    preferenze — ad esempio, se chi prenota chiede un posto 
    vicino al centro (numero medio), o vicino alle estremità, e 
    il sistema cercherà di dare la scelta migliore disponibile; 
    oppure gestisci una lista di attesa quando non ci sono posti 
    liberi.
"""

#definisco una classe per il mio teatro. le istanze hanno una capienza e un registro
#come dizionario inizializzato con il numero di posto come chiave e None a indicare
#come posto vacante. C'è anche una lista d'attesa inizializzata come vuota

class BookingSystem:
    def __init__(self, capienza):
        self.capienza = capienza
        self.registro = {i: None for i in range(1, self.capienza + 1)}
        self.lista_attesa = []
#definisco un metodo d'istanza book per le prenotazioni. Se il nome è già presente,
#viene segnalato che la prenotazione è già effettuata. Viene poi occupato il primo posto
#disponibile nel caso contrario e viene restituito il posto. Se ciò non avviene,
#il nome va in lista d'attesa e viene ritornato False
    def book(self, nome):
        if nome in self.registro.values():
            print(f"{nome} ha già una prenotazione.")
            return None
        for posto, occupante in self.registro.items():
            if occupante == None:
                self.registro[posto] = nome
                return posto
        self.lista_attesa.append(nome)
        return False
#metodo per la cancellazione
    def cancel(self,nome):
        for posto in self.registro.keys():
            if self.registro[posto] == nome:
                self.registro[posto] = None
                return True
        return False
#definisco una prenotazione deluxe, che permette di scegliere il posto più vicino a quello centrale
#se questo è abbastanza vicino (la tolleranza serve a voidare che al cliente venga promesso un posto
#centrale e si ritrovi in uno laterale)
    def book_deluxe_centrale(self,nome):
        scelta_sx = None
        scelta_dx = None
        tolleranza = 5
        for i in range(len(self.registro)//2,len(self.registro)):
            if self.registro[i] == None and i - (len(self.registro) // 2) <= tolleranza:
                scelta_dx = i
                break
        for j in range(len(self.registro)//2, -1, -1):
            if self.registro[j] == None and (len(self.registro) // 2) - i <= tolleranza:
                scelta_sx = j
                break
        if scelta_sx == scelta_dx == None:
            return None
        if abs(scelta_dx - (len(self.registro) // 2)) <= abs(scelta_sx - (len(self.registro)//2)):
            self.registro[scelta_dx] = nome
            return scelta_dx
        self.registro[scelta_sx] = nome
        return scelta_sx
    
    def book_deluxe_laterale(self,nome):
        scelta_sx = -1
        scelta_dx = -1
        tolleranza = 5
        for i in range(len(self.registro), (len(self.registro)//2) - 1,-1):
            if self.registro[i] == None and len(self.registro) - i <= tolleranza:
                scelta_dx = i
                break
        for j in range(1,len(self.registro)//2 +1):
            if self.registro[j] == None and i <= tolleranza:
                scelta_sx = j
                break
        if scelta_sx == scelta_dx == None:
            return None
        if abs(scelta_dx - (len(self.registro))) <= abs(scelta_sx-1):
            self.registro[scelta_dx] = nome
            return scelta_dx
        self.registro[scelta_sx] = nome
        return scelta_sx
    #viene restituito il registro
    def status(self):
        return self.registro
    #vine restituita la lista d'attesa
    def attesa(self):
        return self.lista_attesa

def menu():
    print("\n===SISTEMA DI PRENOTAZIONE===")
    print("1. Prenota un posto")
    print("2. Cancella prenotazione")
    print("3. Visualizza prenotazioni")
    print("4. Lista d'attesa")
    print("5. Gestisci attesa")
    print("6. Esci")
    scelta = input("Scegli un'opzione: ")
    return scelta

#interfaccia mini app

def main():
    print("Benvenuto nel sistema di prenotazione!")
    try:
        #viene creata l'istanza del teatro
        capienza = int(input("Inserire la capienza massima del teatro: "))
        sistema_teatro = BookingSystem(capienza)
    except ValueError:
        print("Input non valido. Riavvia il programma.")
        return
    
    while True:
        #lanciamo il menu
        scelta = menu()
        #vediamo le azioni del menu
        if scelta == "1":
            scelta1 = input(("Hai preferenze sul posto? y/n "))
            if scelta1 == "y":
                scelta2 = input("Centrale o laterale? ")
                if scelta2 == "centrale":
                    nome = input("Fornisci un nome per la prenotazione: ")
                    esito = sistema_teatro.book_deluxe_centrale(nome)
                    if esito == None:
                        print("Impossibile prenotare. Posti pieni!")
                        continue
                    else:
                        print("Prenotazione effettuata con successo")
                        continue
                if scelta2 == "laterale":
                    nome = input("Fornisci un nome per la prenotazione: ")
                    esito = sistema_teatro.book_deluxe_laterale(nome)
                    if esito == None:
                        print("Impossibile prenotare. Posti pieni!")
                        continue
                    else:
                        print("Prenotazione effettuata con successo")
                        continue
            nome = input("Fornisci un nome per la prenotazione: ")
            esito = sistema_teatro.book(nome)
            if esito == None:
                print("Impossibile prenotare. Il nominativo è già presente.")
            elif esito == False:
                print("Non ci sono posti liberi, verrai messo in lista d'attesa.")
            else:
                print("Prenotazione effettuata con successo.")
        elif scelta == "2":
            nome = input("Fornisci il nome dell'utente da cancellare: ")
            esito = sistema_teatro.cancel(nome)
            if esito == False:
                print("La persona non è prenotata ")
            else:
                print("Prenotazione cancellata con successo!")
        elif scelta == "3":
            print(sistema_teatro.status())
        elif scelta == "4":
            print(sistema_teatro.attesa())
        elif scelta == "5":
            if len(sistema_teatro.attesa()) != 0:
                esito = sistema_teatro.book(sistema_teatro.attesa()[0])
                if esito == False:
                    print("Siamo spiacenti, devi aspettare ancora")
                else:
                    print(f"Abbiamo sistemato l'utente {sistema_teatro.attesa()[0]}.")
                    sistema_teatro.attesa().pop(0)
                    
            else:
                print("La lista d'attesa è vuota!")
        elif scelta == "6":
            print("Uscita dal sistema... ")
            break
        else:
            print("Scelta non valida. Riprova.")

if __name__ == "__main__":
    main()
