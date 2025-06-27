""" 
Lettura di un file con gestione di eventuali errori.
Con "r" si intende che il file lo deve solo leggere.
Per quanto riguarda le eccezioni, noi stiamo indicando un errore plausibile con "except FileNotFoundError",
con l'eccezione dopo stiamo dicendo che se dovesse esserci un errore diverso da quello previsto lui lo raccoglie e lo printa comunque a schermo.
"""

try:
    with open("note.txt","r",encoding="utf-8") as file:
        contenuto = file.read()
        print(contenuto)
except FileNotFoundError:
    print("errore, il file non e stato trovato.")
except Exception as e:
    print(f"Errore imprevisto: {e}")




""" struttura base di un processo  """
"""
-try   
-except
-else
-finally """



""" Usata per creare una nostra exception, la RAISE """

x = "hello"

if not type(x) is int:
    raise TypeError("Only integers are allowed")



