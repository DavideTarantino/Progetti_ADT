from models.reparto import Reparto
from db_utilities import Connection
from service.read_reparto import lettura_reparto
import config
import psycopg2
from fastapi.responses import JSONResponse

def modifica_reparto(item: Reparto,id):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    s = lettura_reparto(id)
    head = f'update ospedale.reparto set'
    where_condition = f'where id = {id}'
    termini_da_modificare = []
    params = (item.nome,item.posti_letto,item.numero_medici,item.numero_altro_personale,item.id_specializzazione_reparto)
    if item.nome is not None and item.nome != s.nome:
        termini_da_modificare.append(f"nome = '{item.nome}'")
    if item.posti_letto is not None and item.posti_letto != s.posti_letto:
        termini_da_modificare.append(f"posti_letto = {item.posti_letto}")
    if item.numero_medici is not None and item.numero_medici != s.numero_medici:
        termini_da_modificare.append(f"numero_medici = {item.numero_medici}")
    if item.numero_altro_personale is not None and item.numero_altro_personale != s.numero_altro_personale:
        termini_da_modificare.append(f"numero_altro_personale = {item.numero_altro_personale}")
    if item.id_specializzazione_reparto is not None and item.id_specializzazione_reparto != s.id_specializzazione_reparto:
        termini_da_modificare.append(f"id_specializzazione_reparto = {item.id_specializzazione_reparto}")
    if termini_da_modificare == []:
        print('Non e stato passato niente')
        return
    update_string = ", ".join(termini_da_modificare)
    head = f"{head} {update_string} {where_condition}"
    try:
        c.query_executor(head,params)
        return id
    except Exception as e:
        print(e)
        return None