"""
Essercizio 11 (Calcolatrice)
Scrivere un metodo
def evaluate(expr: str) -> float
che, data in input un'espressione sottoforma di stringa
restituisca il risultato.
N.B. solo ricorsione, non usare metodi come eval.
"""

#creo le mie eccezioni personalizzate
class CalculatorError(Exception):
    pass

class SyntaxErrorExp(CalculatorError):
    def __init__(self, message):
        super().__init__(message)

class DivisionByZeroError(CalculatorError):
    def __init__(self, message):
        super().__init__(message)

#creo una classe che abbia come istanze le singole espressioni
class Expressions:
    def __init__(self, expr: str):
#aggiusto l'espressione in modo che possa essere data in pasto ad _evaluate,
#setto il resto su None
        self.expr = expr.replace(" ","")
        self.result = None
        self.error = None
#provo a valutare l'espressione, altrimenti sollevo le eccezioni
#restituisco l'istanza
    def evaluate(self):
        try:
            self.result = Calculator._evaluate(self.expr)
        except SyntaxErrorExp as e:
            self.error = str(e)
        except DivisionByZeroError as e:
            self.error = str(e)
        return self
#uso __str__ per sovrascrivere il modo in cui l'istanza si presenta    
    def __str__(self):
        if self.error:
            return f"{self.expr} = ERRORE ({self.error})"
        return f"{self.expr} = {self.result}"

class Calculator:

    history = []
#evaluate, in questo caso, è istanza di classe. L'espressione data in input richiama evaluate di Expressions.
#infine viene messa l'istanza in history e viene restituito il risultato
    @classmethod
    def evaluate(cls, expr: str) -> float:
        exp = Expressions(expr).evaluate()
        cls.history.append(exp)
        if exp.error != None:
            return exp.error
        return exp.result 
#il cuore del programma, il metodo _evaluate. Pura ricorsione che rispetta le precedenze delle operazioni spezzando
#la stringa in corrispondenza di esse per poi rilanciare il programma. La condizione di uscita è non avere segni di operazione.
    @staticmethod
    def _evaluate(expr: str) -> float:
        cont = 0
        for i in range(len(expr)):
            if expr[i] == "(":
                cont += 1
            elif expr[i] == ")":
                cont -= 1
        if cont != 0:
            raise SyntaxErrorExp(f"Una parentesi in '{expr}' non è chiusa.")
        for i in range (1,len(expr)):
            if expr[i] in "+-*/" and expr[i-1] in "+-*/":
                raise SyntaxErrorExp(f"'{expr}' non accetta segni consecutivi.")
        if not any(op in expr for op in "+-*/"):
            return float(expr)
        
        if expr[0] == "(" and expr[-1] == ")":
            cont = 1
            for i in range(len(expr) - 2, -1, -1):
                char = expr[i]
                if char == ")":
                    cont += 1
                elif char == "(":
                    cont -= 1
                if cont == 0 and i != 0:
                    break
                elif cont == 0 and i == 0:
                    return Calculator._evaluate(expr[1: len(expr) - 1])
        
        level = 0
        for i in range(len(expr) - 1, -1, -1):
            char = expr[i]
            if char == ")":
                level += 1
            elif char == "(":
                level -= 1
            elif char in "+-" and level == 0:
                if char == "+":
                    left = Calculator._evaluate(expr[:i])
                    right = Calculator._evaluate(expr[i + 1:])
                    return left + right
                elif char == "-":
                    if i == 0:
                        return -Calculator._evaluate(expr[1:])
                    left = Calculator._evaluate(expr[:i])
                    right = Calculator._evaluate(expr[i + 1:])
                    return left - right
        
        level = 0
        for i in range(len(expr) - 1, -1, -1):
            char = expr[i]
            if char == ")":
                level += 1
            elif char == "(":
                level -= 1
            elif char in "*/" and level == 0:
                if char == "*":
                    left = Calculator._evaluate(expr[:i])
                    right = Calculator._evaluate(expr[i + 1:])
                    return left * right
                elif char == "/":
                    left = Calculator._evaluate(expr[:i])
                    right = Calculator._evaluate(expr[i + 1:])
                    if right == 0:
                        raise DivisionByZeroError("Divisione per zero non consentita")
                    return left / right
#metodo per richiamare la cronologia delle classi    

    @classmethod
    def show_history(cls):
        print("\n History of operations:")
        for i, element in enumerate(cls.history, 1):
            print(f" {i}) {element}")
#menu mini app

def menu():
    print("\n ====CALCOLATRICE====")
    print("1. Inserisci espressione")
    print("2. Visualizza storico operazioni")
    print("3. Esci")
    scelta = input("Scegli un'opzione: ")
    return scelta

#mini app terminale
def main():
    print("Benvenuto nella tua calcolatrice")
    while True:

        scelta = menu()
        if scelta == "1":
            expr = input("Inserisci la tua espressione: ")
            print(Calculator.evaluate(expr))
             
        elif scelta == "2":
            Calculator.show_history()
        elif scelta == "3":
            print("Chiusura in corso... Arrivederci!")
            break
        else:
            print("Scelta non valida. Riprova.")

if __name__ == "__main__":
    main()
        
    
    
