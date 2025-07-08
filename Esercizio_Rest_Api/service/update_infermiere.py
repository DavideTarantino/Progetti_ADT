from models.infermiere import Infermiere
from db_utilities import Connection
from service.read_infermiere import lettura_infermiere
import config

def modifica_infermiere(item: Infermiere, id):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    r = lettura_infermiere(id)
    head = f"update ospedale.infermiere set"
    where_condition = f"where id = {id}"
    termini_da_modificare = []
    if item.matricola is not None and item.matricola != r.matricola:
        termini_da_modificare.append(f"matricola = '{item.matricola}'")
    if item.nome is not None and item.nome != r.nome:
        termini_da_modificare.append(f"nome = '{item.nome}'")
    if item.cognome is not None and item.cognome != r.cognome:
        termini_da_modificare.append(f"cognome = '{item.cognome}'")
    if item.cognome is not None and item.cognome != r.cognome:
        termini_da_modificare.append(f"cognome = '{item.cognome}'") 
    if item.tipo_spec is not None and item.tipo_spec != r.tipo_spec:
        termini_da_modificare.append(f"tipo_spec = '{item.tipo_spec}'")
    if item.id_reparto is not None and item.id_reparto != r.id_reparto:
        termini_da_modificare.append(f"id_reparto = '{item.id_reparto}'")
    if item.id_specializzazione is not None and item.id_specializzazione != r.id_specializzazione:
        termini_da_modificare.append(f"id_specializzazione = '{item.id_specializzazione}'")
    if termini_da_modificare == []:
        print('Non è stato passato niente')
        return
    update_string = ", ".join(termini_da_modificare)
    head = f"{head} {update_string} {where_condition}" 
    params = (item.nome,item.cognome,item.tipo_spec,item.id_reparto,item.id_specializzazione)
    try:
        c.query_executor(head,params)
        return id
    except Exception as e:
        print(e)