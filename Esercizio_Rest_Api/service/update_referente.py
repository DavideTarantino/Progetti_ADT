from models.referente import Referente
from db_utilities import Connection
from service.read_referente import lettura_referente
import config
import psycopg2
from fastapi.responses import JSONResponse

def modifica_referente(item: Referente,id):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    r = lettura_referente(id)
    head = f"update ospedale.referente set"
    where_condition = f"where id = {id}"
    termini_da_modificare = []
    if item.mat_medico is not None and item.mat_medico != r.mat_medico:
        termini_da_modificare.append(f"mat_medico = '{item.mat_medico}'")
    if item.mat_referente is not None and item.mat_referente != r.mat_referente:
        termini_da_modificare.append(f"mat_referente = '{item.mat_referente}'")
    if termini_da_modificare == []:
        print('Non è stato passato niente')
        return
    update_string = ", ".join(termini_da_modificare)
    head = f"{head} {update_string} {where_condition}" 
    params = (item.mat_medico,item.mat_referente,item.id)
    try:
        c.query_executor(head,params)
        return id
    except Exception as e:
        print(e)

