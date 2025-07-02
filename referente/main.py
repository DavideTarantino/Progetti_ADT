from fastapi import FastAPI,Response
from models.referente import Referente
import psycopg2
import json
from service.read_referente import lettura_referente
from service.insert_referente import inserimento_referente
import config


app = FastAPI()

@app.get("/referente/{id}")
def get_referente(id):
    r = Response()
    return_value = lettura_referente(id)
    if return_value == "non esiste":
        r.status_code = 404
        return r
    elif return_value == "errore":
        r.status_code = 500
        return r
    else:
        return return_value
    return return_value

@app.post("/referente")
def post_referente(item: Referente):
    columns = config.colonne
    return_value = inserimento_referente(item,columns)
    return return_value
    



