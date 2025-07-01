from read_file import ReadQuery
import os
import config
import db_utilies

dc = db_utilies.Connection()
r = ReadQuery()

class Scorritore():
    def gen_path():
        estratti = []
        for nome_tabella in config.list_tabelle:
            estratti.append(f"sql/create_{nome_tabella}.sql")
            estratti.append(f"sql/insert_{nome_tabella}.sql")
        return estratti
    
query_sql = Scorritore.gen_path()

for x in query_sql:
    print(x)
    query = r.read(x)
    dc.query_db(query)
    
dc.get_medici_per_referente('M001')
dc.conta_reparti_per_specializzazione(1)
dc.medici_raggruppati_per_referente()
