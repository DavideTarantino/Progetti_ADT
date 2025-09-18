from models.email import Email,EmailU
from services.read_email import lettura_email
from db_utilities import Connection
import config



def modifica_email(item: EmailU,id_email):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    r = lettura_email(id_email)
    head = f'update email set'
    where_condition = f"where id_email = {id_email} "
    termini_da_modificare = []
    if item.codice_template is not None and item.codice_template != r.codice_template:
        termini_da_modificare.append(f"codice_template = '{item.codice_template}' ")
    if item.descrizione is not None and item.descrizione != r.descrizione:
        termini_da_modificare.append(f"descrizione = '{item.descrizione}' ")
    if item.messaggio is not None and item.messaggio != r.messaggio:
        termini_da_modificare.append(f"messaggio = '{item.messaggio}' ")
    if termini_da_modificare == []:
        print("Non è stato passato nulla")
        return
    update_string = ", ".join(termini_da_modificare)
    head = f'{head} {update_string} {where_condition}'
    params = (item.codice_template,item.descrizione,item.messaggio)
    try:
        c.query_executor(head,params)
        return id_email
    except Exception as e:
        print(e)