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
 
 
app = FastAPI()

@app.get("/utenti/{cf}")
def get_utenti(cf: str):
    return_value = lettura_utenti(cf)
    if return_value == 'non esiste':
        return JSONResponse(status_code=404, content={"error": f"risorsa con cf {cf} non trovata"})
    elif return_value == 'errore':
        return JSONResponse(status_code=500, content={'error':'Errore'})
    else:
        return return_value
 
@app.post("/utenti")
def post_utente(item: Utenti):
    return_value = inserimento_utente(item)
    if return_value is None:
        return JSONResponse(status_code=500, content={"error": "il server non è raggiungibile"})
    else:
        return JSONResponse(status_code=200, content={"message": f"dati inseriti correttamente, risorsa con id: {return_value}"})


 
 
 
 

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app,host=config.API_HOST,port=config.API_PORT)



