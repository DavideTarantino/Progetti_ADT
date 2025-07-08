#IMPORT GENERICI
from fastapi import FastAPI,Response
from fastapi.responses import JSONResponse
import config
import uvicorn
from db_utilities import Connection
#IMPORT DI MEDICO
from models.medico import Medico
from service.read_medico import lettura_medico
from service.insert_medico import inserimento_medico
from service.update_medico import modifica_medico
from service.delete_medico import delete_medico

#IMPORT DI REFERENTE
from models.referente import Referente
from service.read_referente import lettura_referente
from service.insert_referente import inserimento_referente
from service.update_referente import modifica_referente
from service.delete_referente import delete_referente

#IMPORT DI REPARTO
from models.reparto import Reparto
from service.read_reparto import lettura_reparto
from service.insert_reparto import inserimento_reparto
from service.update_reparto import modifica_reparto
from service.delete_reparto import elimina_reparto


#IMPORT DI SPECIALIZZAZIONE
from models.specializzazione import Specializzazione
from service.read_specializzazione import lettura_specializzazioni
from service.insert_specializzazione import inserimento_specializzazione
from service.update_specializzazione import modifica_specializzazione
from service.delete_specializzazione import elimina_specializzazione

#IMPORT DI INFERMIERE
from models.infermiere import Infermiere
from service.read_infermiere import lettura_infermiere
from service.read_composta import lettura_composta
from service.update_infermiere import modifica_infermiere


app = FastAPI()


#SEZIONE MEDICO

@app.get("/medico/{id}")
def get_medico(id):
    return_value = lettura_medico(id)
    if return_value == 'non esiste':
        return JSONResponse(status_code=404, content={"error": f"risorsa con id {id} non trovata"})
    elif return_value == 'errore':
        return JSONResponse(status_code=500, content={'error':'Errore'})
    else:
        return JSONResponse(status_code=200, content=return_value.dict())

@app.post("/medico")
def post_medico(item: Medico):
    return_value = inserimento_medico(item)
    if return_value is None:
        return JSONResponse(status_code=500, content={"error": "il server non è raggiungibile"})
    else:
        return JSONResponse(status_code=200, content={"message": f"dati inseriti correttamente, risorsa con id: {return_value}"})

@app.put("/medico/{id}")
def put_medico(item:Medico,id):
    return_value = modifica_medico(item,id)
    if return_value is not None:
        return JSONResponse(status_code=200, content={"message": f"dati modificati correttamente, risorsa con id: {id}"})
    else:
        return JSONResponse(status_code=500, content={"error": "il server non è raggiungibile"})
    
@app.delete("/medico/{id}")
def del_medico(id):
    return_value = delete_medico(id)
    if return_value is not None:
        return JSONResponse(status_code=200, content={"message": f"risorsa con id: {id} eliminata correttamente"})
    else:
        return JSONResponse(status_code=500, content={"error": "il server non è raggiungibile"})


#SEZIONE REFERENTE

@app.get("/referente/{id}")
def get_referente(id):
    return_value = lettura_referente(id)
    if return_value == 'non esiste':
        return JSONResponse(status_code=404, content={"error": f"referente con id {id} non trovato"})
    elif return_value == 'errore':
        return JSONResponse(status_code=500, content={'error':'Errore'})
    else:
        return JSONResponse(status_code=200, content=return_value.dict())

@app.post("/referente")
def post_referente(item: Referente):
    return_value = inserimento_referente(item)
    if return_value is None:
        return JSONResponse(status_code=500, content={"error": "il server non è raggiungibile"})
    else:
        return JSONResponse(status_code=200, content={"message": f"dati inseriti correttamente, risorsa con id: {return_value}"})

@app.put("/referente/{id}")
def put_referente(item:Referente,id):
    return_value = modifica_referente(item,id)
    if return_value is not None:
        return JSONResponse(status_code=200, content={"message": f"dati modificati correttamente, risorsa con id: {id}"})
    else:
        return JSONResponse(status_code=500, content={"error": "il server non è raggiungibile"})
    
@app.delete("/referente/{id}")
def del_referente(id):
    return_value = delete_referente(id)
    if return_value is not None:
        return JSONResponse(status_code=200, content={"message": f"risorsa con id: {id} eliminata correttamente"})
    else:
        return JSONResponse(status_code=500, content={"error": "il server non è raggiungibile"})


#SEZIONE REPARTO

@app.get("/reparto/{id}")
def get_reparto(id):
    return_value = lettura_reparto(id)
    if return_value == 'non esiste':
        return JSONResponse(status_code=404, content={"error": f"reparto con id {id} non trovato"})
    elif return_value == 'errore':
        return JSONResponse(status_code=500, content={'error':'Errore'})
    else:
        return JSONResponse(status_code=200, content=return_value.model_dump())

@app.post("/reparto")
def post_reparto(item: Reparto):
    return_value = inserimento_reparto(item)
    if return_value is None:
        return JSONResponse(status_code=500, content={"error": "il server non è raggiungibile"})
    else:
        return JSONResponse(status_code=200, content={"message": f"dati inseriti correttamente, risorsa con id: {return_value}"})
    
@app.put("/reparto/{id}")
def put_reparto(item: Reparto, id):
    return_value = modifica_reparto(item,id)
    if return_value is not None:
        return JSONResponse(status_code=200, content={"message": f"dati modificati correttamente, risorsa con id: {id}"})
    else:
        return JSONResponse(status_code=500, content={"error": "il server non è raggiungibile"})
    
    
@app.delete("/reparto/{id}")
def delete_reparto(id):
    return_value = elimina_reparto(id)
    if return_value is not None:
        return JSONResponse(status_code=200, content={"message": f"dati eliminati correttamente, risorsa con id: {id}"})
    else:
        return JSONResponse(status_code=500, content={"error": "il server non è raggiungibile"})
    



#SEZIONE SPECIALIZZAZIONE

@app.get("/specializzazione/{id}")
def get_specializzazione(id):
    return_value = lettura_infermiere(id)
    if return_value == 'non esiste':
        return JSONResponse(status_code=404, content={"error": f"specializzazione con id: {id} non trovata"})
    elif return_value == 'errore':
        return JSONResponse(status_code=500, content={'error':'Errore'})
    else:
        return JSONResponse(status_code=200, content=return_value.dict())

@app.post("/specializzazione")
def post_specializzazione(item: Specializzazione):
    return_value = inserimento_specializzazione(item)
    if return_value is None:
        return JSONResponse(status_code=500, content={"error": "il server non è raggiungibile"})
    else:
        return JSONResponse(status_code=200, content={"message": f"dati inseriti correttamente, risorsa con id: {return_value}"})
        

@app.put("/specializzazione/{id}")
def put_specializzazione(item:Specializzazione,id):
    return_value = modifica_specializzazione(item,id)
    if return_value is not None:
        return JSONResponse(status_code=200, content={"message": f"dati modificati correttamente, risorsa con id: {id}"})
    else:
        return JSONResponse(status_code=500, content={"error": "il server non è raggiungibile"})
    

@app.delete("/specializzazione/{id}")
def delete_specializzazione(id):
    return_value = elimina_specializzazione(id)
    if return_value is not None:
        return JSONResponse(status_code=200, content={"message": f"dati eliminati correttamente, risorsa con id: {id}"})
    else:
        return JSONResponse(status_code=500, content={"error": "il server non è raggiungibile"})
    
#SEZIONE INFERMIERE

@app.get("/infermiere/{id}")
def get_specializzazione(id):
    return_value = lettura_infermiere(id)
    if return_value == 'non esiste':
        return JSONResponse(status_code=404, content={"error": f"specializzazione con id: {id} non trovata"})
    elif return_value == 'errore':
        return JSONResponse(status_code=500, content={'error':'Errore'})
    else:
        return JSONResponse(status_code=200, content=return_value.dict())

@app.put("/infermiere/{id}")
def put_infermiere(item:Infermiere, id):
    return_value = modifica_infermiere(item,id)
    if return_value is not None:
        return JSONResponse(status_code=200, content={"message": f"dati modificati correttamente, risorsa con id: {id}"})
    else:
        return JSONResponse(status_code=500, content={"error": "il server non è raggiungibile"})
    


    
@app.get("/composta/{nome_completo}")
def get_composta(nome_completo):
    return_value = lettura_composta(nome_completo)
    if return_value == 'non esiste':
        return JSONResponse(status_code=404, content={"error": f"specializzazione con nome_completo: {nome_completo} non trovata"})
    elif return_value == 'errore':
        return JSONResponse(status_code=500, content={'error':'Errore'})
    else:
        return JSONResponse(status_code=200, content=return_value)

    


if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app,host=config.API_HOST,port=config.API_PORT)