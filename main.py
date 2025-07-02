from fastapi import FastAPI,Response
from models.specializzazione import Specializzazione
import psycopg2
import json
from service.read_specializzazione import lettura_specializzazioni
from service.insert_specializzazione import inserimento_specializzazione
import config


app = FastAPI()

@app.get("/specializzazione/{abbreviazione}")
def get_specializzazione(abbreviazione):
    r = Response()
    return_value = lettura_specializzazioni(abbreviazione)
    if return_value == "non esiste":
        r.status_code = 404
        return r
    elif return_value == "errore":
        r.status_code = 500
        return r
    else:
        return return_value
    return return_value

@app.post("/specializzazione")
def post_specializzazione(item: Specializzazione):
    columns = config.colonne
    return_value = inserimento_specializzazione(item,columns)
    return return_value
    



