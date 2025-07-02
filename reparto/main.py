from fastapi import FastAPI,Response
from models.reparto import Reparto
import psycopg2
import json
from service.read_reparto import lettura_reparto
from service.insert_reparto import inserimento_reparto
import config


app = FastAPI()

@app.get("/reparto/{id}")
def get_reparto(id):
    r = Response()
    return_value = lettura_reparto(id)
    if return_value == "non esiste":
        r.status_code = 404
        return r
    elif return_value == "errore":
        r.status_code = 500
        return r
    else:
        return return_value
    return return_value

@app.post("/reparto")
def post_reparto(item: Reparto):
    columns = config.colonne
    return_value = inserimento_reparto(item,columns)
    return return_value
    



