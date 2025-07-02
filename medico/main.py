from fastapi import FastAPI,Response
from models.medico import Medico
import psycopg2
import json
from service.read_medico import lettura_medico
from service.insert_medico import inserimento_medico
import config


app = FastAPI()

@app.get("/medico/{id}")
def get_medico(id):
    r = Response()
    return_value = lettura_medico(id)
    if return_value == "non esiste":
        r.status_code = 404
        return r
    elif return_value == "errore":
        r.status_code = 500
        return r
    else:
        return return_value
    return return_value

@app.post("/medico")
def post_medico(item: Medico):
    columns = config.colonne
    return_value = inserimento_medico(item,columns)
    return return_value
    