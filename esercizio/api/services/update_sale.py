from models.sale import SaleUpdate
from services.read_sale import lettura_sale
from db_utilities import Connection
import config



def modifica_sala(item: SaleUpdate,cod_sala):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    r = lettura_sale(cod_sala)
    head = f'update sale set'
    where_condition = f"where cod_sala = '{cod_sala}' "
    termini_da_modificare = []
    if item.cod_sala is not None and item.cod_sala != r.cod_sala:
        termini_da_modificare.append(f"cod_sala = '{item.cod_sala}' ")
    if item.nome is not None and item.nome != r.nome:
        termini_da_modificare.append(f"nome = '{item.nome}' ")
    if item.capienza is not None and item.capienza != r.capienza:
        termini_da_modificare.append(f"capienza = {item.capienza} ")
    if item.manutenzione is not None and item.manutenzione != r.manutenzione:
        termini_da_modificare.append(f"manutenzione = {item.manutenzione} ")
    if item.disponibilita_giorni is not None and item.disponibilita_giorni != r.disponibilita_giorni:
        termini_da_modificare.append(f"disponibilita_giorni = '{item.disponibilita_giorni}' ")
    if item.disponibilita_orari is not None and item.disponibilita_orari != r.disponibilita_orari:
        termini_da_modificare.append(f"disponibilita_orari = '{item.disponibilita_orari}' ")
    if termini_da_modificare == []:
        print("Non è stato passato nulla")
        return
    update_string = ", ".join(termini_da_modificare)
    head = f'{head} {update_string} {where_condition}'
    params = (item.cod_sala,item.nome,item.capienza,item.manutenzione,item.disponibilita_giorni,item.disponibilita_orari)
    try:
        c.query_executor(head,params)
        return cod_sala
    except Exception as e:
        print(e)