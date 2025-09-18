#IMPORT GENERICI
from fastapi import FastAPI,Response
from fastapi.responses import JSONResponse
import config
import uvicorn
from db_utilities import Connection

#IMPORT UTENTI
from models.utenti import Utenti
from services.insert_utenti import inserimento_utente
from services.read_utenti import lettura_utenti 

#IMPORT SALE
from models.sale import Sale
from services.read_sale import lettura_sale
from models.sale import SaleUpdate
from services.read_sale import lettura_sale
from services.update_sale import modifica_sala
 
#IMPORT PRENOTAZIONI
from services.read_prenotazioni import lettura_prenotazioni
from models.prenotazioni import Prenotazioni
from services.update_prenotazioni import modifica_prenotazione

#IMPORT EMAIL
from models.email import Email
from services.read_email import lettura_email

app = FastAPI()

#API UTENTE

@app.get("/utenti/{cf}")
def get_utenti(cf: str):
    return_value = lettura_utenti(cf)
    if return_value == 'non esiste':
        return JSONResponse(status_code=404, content={"error": f"risorsa con cf {cf} non trovata"})
    elif return_value == 'errore':
        return JSONResponse(status_code=500, content={'error':'Errore'})
    else:
        return return_value
    
@app.get("/sale/{cod_sala}")
def get_sale(cod_sala):
    return_value = lettura_sale(cod_sala)
    if return_value == 'non esiste':
        return JSONResponse(status_code=404, content={"error": f"risorsa con cod_sala {cod_sala} non trovata"})
    elif return_value == 'errore':
        return JSONResponse(status_code=500, content={'error':'Errore'})
    else:
        return return_value

@app.get("/prenotazioni/{codice_prenotazioni}")
def get_prenotazioni(codice_prenotazioni):
    return_value = lettura_prenotazioni(codice_prenotazioni)
    if return_value == 'non esiste':
        return JSONResponse(status_code=404, content={"error": f"risorsa con cod_sala {codice_prenotazioni} non trovata"})
    elif return_value == 'errore':
        return JSONResponse(status_code=500, content={'error':'Errore'})
    else:
        return return_value
    
@app.get("/email/{email}")
def get_email(email):
    return_value = lettura_email(email)
    if return_value == 'non esiste':
        return JSONResponse(status_code=404, content={"error": f"risorsa con cf {email} non trovata"})
    elif return_value == 'errore':
        return JSONResponse(status_code=500, content={'error':'Errore'})
    else:
        return return_value
 
@app.post("/utenti")
def post_utente(item: Utenti):
    return_value = inserimento_utente(item)
    if return_value is None or return_value == "errore":
        return JSONResponse(status_code=500, content={"error": "Il server non è raggiungibile"})
    if return_value == "utente_presente":
        return JSONResponse(status_code=409, content={"error": f"L'utente che stai cercando di inserire è gia presente"})
    if return_value == "utente_riattivato":
        return JSONResponse(status_code=200, content={"message": f"L'utente è stato riattivato"})
    else:
        return JSONResponse(status_code=200, content={"message": f"dati inseriti correttamente, risorsa con id: {return_value}"})
 

@app.put("/sale/{cod_sale}")
def put_sale(item:SaleUpdate,cod_sale):
    return_value = modifica_sala(item,cod_sale)
    if return_value is None:
        return JSONResponse(status_code=204, content={"message": "nessuna modifica effettuata"})
    if return_value is not None:
        return JSONResponse(status_code=200, content={"message": f"dati modificati correttamente, risorsa con id: {return_value}"})
    else:
        return JSONResponse(status_code=500, content={"error": "il server non è raggiungibile"})
    
    
    
    
@app.put("/prenotazionio/{cod_prenotazione}")
def put_sale(item:Prenotazioni,cod_prenotazione):
    return_value = modifica_prenotazione(item,cod_prenotazione)
    if return_value is None:
        return JSONResponse(status_code=204, content={"message": "nessuna modifica effettuata"})
    if return_value is not None:
        return JSONResponse(status_code=200, content={"message": f"dati modificati correttamente, risorsa con id: {return_value}"})
    else:
        return JSONResponse(status_code=500, content={"error": "il server non è raggiungibile"})
 

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app,host=config.API_HOST,port=config.API_PORT)



