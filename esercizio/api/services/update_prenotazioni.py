from models.prenotazioni import PrenotazioniU
from services.read_prenotazioni import lettura_prenotazioni
from db_utilities import Connection
import config



def modifica_prenotazione(item: PrenotazioniU,cod_prenotazione):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    r = lettura_prenotazioni(cod_prenotazione)
    head = f'update prenotazioni set'
    where_condition = f"where cod_prenotazione = '{cod_prenotazione}' "
    termini_da_modificare = []
    if item.cod_prenotazione is not None and item.cod_prenotazione != r[0].cod_prenotazione:
        termini_da_modificare.append(f"cod_prenotazione = '{item.cod_prenotazione}' ")
    if item.cod_sala is not None and item.cod_sala != r[0].cod_sala:
        termini_da_modificare.append(f"cod_sala = '{item.cod_sala}' ")
    if item.cf_utente is not None and item.cf_utente != r[0].cf_utente:
        termini_da_modificare.append(f"cf_utente = '{item.cf_utente}' ")
    if item.giorno is not None and item.giorno != r[0].giorno:
        termini_da_modificare.append(f"giorno = '{item.giorno}' ")
    if item.fascia_oraria is not None and item.fascia_oraria != r.fascia_oraria:
        termini_da_modificare.append(f"fascia_oraria = '{item.fascia_oraria}' ")
    if item.partecipanti_previsti is not None and item.partecipanti_previsti != r.partecipanti_previsti:
        termini_da_modificare.append(f"partecipanti_previsti = {item.partecipanti_previsti} ")
    if termini_da_modificare == []:
        print("Non è stato passato nulla")
        return
    update_string = ", ".join(termini_da_modificare)
    head = f'{head} {update_string} {where_condition}'
    params = (item.cod_prenotazione,item.cod_sala,item.cf_utente,item.giorno,item.fascia_oraria,item.partecipanti_previsti,item.created_at)
    try:
        c.query_executor(head,params)
        return cod_prenotazione
    except Exception as e:
        print(e)