import config
from fastapi import FastAPI, status
from fastapi.responses import JSONResponse
from service.read_medico import read_medico_by_id
from service.insert_medico import insert_medico_service
from models.medico import Medico
 
app = FastAPI()
 
@app.get('/medico/{id}')
def get_medico(id):
    return_value = read_medico_by_id(id)
    if return_value == "non esiste":
        return JSONResponse(status_code=404,content={'message':f'Risorsa con id {id} non trovata'})
    elif return_value == "errore":
        return JSONResponse(status_code=500,content={'error':'Errore'})
    else:
        return JSONResponse(status_code=201, content=return_value.dict())
 
@app.post('/medico')
def insert_medico(medico: Medico):
    columns = config.colonne_medico
    if medico is None:
        return JSONResponse(status_code=400, content={"error": "Medico mancante"})
    id_insert = insert_medico_service(medico, columns)
    if id_insert is None:
        return JSONResponse(status_code=500, content={"error": "Errore inserimento"})
    return JSONResponse(status_code=201, content={"message": f"Creato correttamente il medico con id {id_insert}"})
 
   
 
if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app,host=config.API_HOST,port=config.API_PORT)