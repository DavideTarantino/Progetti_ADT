#IMPORT GENERICI
from fastapi import FastAPI,Response
from fastapi.responses import JSONResponse
import config as config
import uvicorn
from db_utilities import Connection

#IMPORT PRODOTTI
from services.read_prodotti_generale import lettura_prodotti
from services.read_prodotto_id import lettura_prodotti_id

#IMPORT AVVISI
from services.read_avvisi import lettura_avvisi
from datetime import datetime

#IMPORT GIACENZE
from services.update_giacenze import update_giacenze_ricarica
from services.update_giacenze import update_giacenze_vendita
from models.giacenze import Giacenze

#IMPORT DISPONIBILITA
from services.verifica_disponibilità import verifica_disponibilita
from models.disponibilita import Disponibilita


app = FastAPI()

@app.get("/prodotti")
def get_prodotti_all(codice_macchinetta):
    return_value = lettura_prodotti(codice_macchinetta)
    if return_value == 'errore':
        return JSONResponse(status_code=404, content={"error": "risorse non trovate"})
    else:
        return return_value
    

@app.get("/prodotti/{codice_articolo}")
def get_prodotti_id(codice_macchinetta,codice_articolo):
    return_value = lettura_prodotti_id(codice_macchinetta,codice_articolo)
    if return_value == 'errore':
        return JSONResponse(status_code=404, content={"error": f"risorsa con codice:({codice_articolo}) non trovata"})
    else:
        return JSONResponse(status_code=200, content=return_value.dict())

@app.get("/avvisi")
def get_avvisi(codice_macchinetta: int,data: datetime,messaggio: str,codice_articolo: str):
    return_value = lettura_avvisi(codice_macchinetta,data,messaggio,codice_articolo)
    if return_value == 'errore':
        return JSONResponse(status_code=404, content={"error": f"errori con data successiva/uguale al: {data} non trovati"})
    else:
        return return_value
    

@app.put("/magazzino/carico")
def put_giacenze(item:Giacenze):
    return_value = update_giacenze_ricarica(item,item.codice_macchinetta,item.codice_articolo,item.quantita)
    if return_value == "UPDATE 1":
        return JSONResponse(status_code=200, content={"message": f"dati modificati correttamente, risorsa con codice:({item.codice_articolo}) aggiunti {item.quantita} pezzi"})
    else:
        return JSONResponse(status_code=500, content={"error": f"Il prodotto che stai provando ad aggiungere con codice:({item.codice_articolo}) non esiste"})


@app.get("/disponibilita")
def get_disponibilita(codice_articolo):
    return_value = verifica_disponibilita(codice_articolo)
    if return_value == 'errore':
        return JSONResponse(status_code=404, content={"error": f"risorsa con codice_articolo:({codice_articolo}) non trovata"})
    else:
        return JSONResponse(status_code=200, content=return_value.dict())

    
@app.put("/magazzino/vendita")
def put_giacenze_vendita(item:Giacenze):
    return_value = update_giacenze_vendita(item,item.codice_articolo,item.quantita)
    if return_value == "UPDATE 1":
        return JSONResponse(status_code=200, content={"message": f"dati modificati correttamente, risorsa con codice:({item.codice_articolo}), venduti {item.quantita} pezzi"})
    else:
        return JSONResponse(status_code=500, content={"error": f"Il prodotto che stai provando ad modificare con codice:({item.codice_articolo}) non esiste"})



if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app,host=config.API_HOST,port=config.API_PORT)