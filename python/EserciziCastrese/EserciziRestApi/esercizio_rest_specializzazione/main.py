import config
from fastapi import FastAPI, status
from fastapi.responses import JSONResponse
from service.read_specializzazione import read_specializzazione_by_id
from service.insert_specializzazione import insert_specializzazione_service
from models.specializzazione import Specializzazione
 
app = FastAPI()
 
@app.get('/specializzazione/{id}')
def get_specializzazione(id):
    return_value = read_specializzazione_by_id(id)
    if return_value == "non esiste":
        return JSONResponse(status_code=404,content={'message':f'La specializzazione con id {id} non esiste'})
    elif return_value == "errore":
        return JSONResponse(status_code=500,content={'error':'Errore'})
    else:
        return JSONResponse(status_code=201, content=return_value.dict())
 
@app.post('/specializzazione')
def insert_specializzazione(specializzazione: Specializzazione):
    columns = config.colonne_specializzazione
    if specializzazione is None:
        return JSONResponse(status_code=400, content={"error": "Specializzazione non esistente"})
    id_insert = insert_specializzazione_service(specializzazione, columns)
    if id_insert is None:
        return JSONResponse(status_code=500, content={"error": "Errore inserimento"})
    return JSONResponse(status_code=201, content={"message": f"Specializzazione creata correttamente con id {id_insert}"})
 
   
 
if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app,host=config.API_HOST,port=config.API_PORT)