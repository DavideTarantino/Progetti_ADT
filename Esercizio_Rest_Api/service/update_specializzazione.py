from models.specializzazione import Specializzazione
from db_utilities import Connection
from service.read_specializzazione import lettura_specializzazioni
import config
import psycopg2
from fastapi.responses import JSONResponse

def modifica_specializzazione(item: Specializzazione,id):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    s = lettura_specializzazioni(id)
    head = f'update ospedale.specializzazione set'
    where_condition = f'where id = {id}'
    termini_da_modificare = []
    if item.abbreviazione is not None and item.abbreviazione != s.abbreviazione:
        termini_da_modificare.append(f"abbreviazione = '{item.abbreviazione}'")
    if item.nome_completo is not None and item.nome_completo != s.nome_completo:
        termini_da_modificare.append(f"nome_completo = '{item.nome_completo}'")
    if termini_da_modificare == []:
        print('Non e stato passato niente')
        return
    update_string = ", ".join(termini_da_modificare)
    head = f"{head} {update_string} {where_condition}"
    params = (item.abbreviazione,item.nome_completo,item.id)
    try:
        c.query_executor(head,params)
        return id
    except Exception as e:
        print(e)
        return None
