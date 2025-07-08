from models.query_composta import QComposta
from db_utilities import Connection
import config
import psycopg2

def lettura_composta(nome_completo):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    query = f'''
select m.nome, m.cognome, r.nome as nome_reparto, s.nome_completo as Specializzazione
from ospedale.medico m
inner join ospedale.reparto r on m.id_specializzazione = r.id_specializzazione_reparto
inner join ospedale.specializzazione s on s.id = r.id_specializzazione_reparto
where s.nome_completo = '{nome_completo}'
    '''
    try:
        results = c.fetch_query(query)
        if results is None:
            return "non esiste"
        composto_dict = {
            "nome": results[0][0],
            "cognome": results[0][1],
            "nome_reparto": results[0][2],
            "specializzazione": results[0][3]
            }
        return QComposta(**composto_dict)
    except Exception as e:
        print(e)
        return "errore"
