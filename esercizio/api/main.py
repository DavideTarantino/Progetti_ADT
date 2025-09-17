#IMPORT GENERICI
from fastapi import FastAPI,Response
from fastapi.responses import JSONResponse
import config
import uvicorn
from db_utilities import Connection
from services.insert_utenti import inserimento_utente
from models.utenti import Utenti
 
app = FastAPI()
 
@app.post("/utenti")
def post_referente(item: Utenti):
    return_value = inserimento_utente(item)
    if return_value is None:
        return JSONResponse(status_code=500, content={"error": "il server non è raggiungibile"})
    else:
        return JSONResponse(status_code=200, content={"message": f"dati inseriti correttamente, risorsa con id: {return_value}"})


 
 
 
 

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app,host=config.API_HOST,port=config.API_PORT)



