#IMPORT GENERICI
from fastapi import FastAPI,Response
from fastapi.responses import JSONResponse
import config
import uvicorn
from db_utilities import Connection

#IMPORT PRODOTTI GENERALE
from services.read_prodotti_generale import lettura_prodotti
from services.read_prodotto_id import lettura_prodotti_id


app = FastAPI()

@app.get("/prodotti")
def get_prodotti_all():
    return_value = lettura_prodotti()
    if return_value == 'errore':
        return JSONResponse(status_code=404, content={"error": "risorse non trovate"})
    else:
        return JSONResponse(status_code=200, content=return_value.dict())
    

@app.get("/prodotti/{id}")
def get_prodotti_id(id):
    return_value = lettura_prodotti_id(id)
    if return_value == 'errore':
        return JSONResponse(status_code=404, content={"error": f"risorsa con id {id} non trovata"})
    else:
        return JSONResponse(status_code=200, content=return_value.dict())



if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app,host=config.API_HOST,port=config.API_PORT)