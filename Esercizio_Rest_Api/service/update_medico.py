from models.medico import Medico
from service.read_medico import lettura_medico
from db_utilities import Connection
import config

def modifica_medico(item: Medico, id):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    s = lettura_medico(id)
    head = f'update ospedale.medico set'
    params = (item.nome,item.cognome,item.matricola,item.ruolo,item.id_specializzazione)
    where_condition = f'where id = {id}'
    termini_da_modificare = []
    if item.nome is not None and item.nome != s.nome:
        termini_da_modificare.append(f"nome = '{item.nome}'")
    if item.cognome is not None and item.cognome != s.cognome:
        termini_da_modificare.append(f"cognome = '{item.cognome}'")
    if item.matricola is not None and item.matricola != s.matricola:
        termini_da_modificare.append(f"matricola = '{item.matricola}'")
    if item.ruolo is not None and item.ruolo != s.ruolo:
        termini_da_modificare.append(f"ruolo = '{item.ruolo}'")
    if item.id_specializzazione is not None and item.id_specializzazione != s.id_specializzazione:
        termini_da_modificare.append(f"id_specializzazione = '{item.id_specializzazione}'")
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
