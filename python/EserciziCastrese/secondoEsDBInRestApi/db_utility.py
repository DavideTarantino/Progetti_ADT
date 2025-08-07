import psycopg2 as pg
import config as conf
import json as js
from fastapi import FastAPI
app = FastAPI()


class DBUtility():
    try:
        connection = pg.connect(dbname = conf.DATABASE,user= conf.USERNAME,host=conf.HOST,password=conf.PASSWORD,port=conf.PORT)
    except (pg.DatabaseError, Exception) as error:
        print(error)
    cur = connection.cursor()

    def __init__(self):
        pass

    def db_querys(self,query):
        self.cur.execute(query)

    def prima_query(self, ref_mat):
        self.cur.execute(f"select * from ospedale.referente where mat_referente = '{ref_mat}'")
        risultato = self.cur.fetchall()
        return risultato   

    def seconda_query(self,sigla):
        self.cur.execute(f"select count(*) from ospedale.reparto where id_specializzazione_reparto = {sigla}")
        risultato = self.cur.fetchone()[0]
        return risultato  

    def terza_query(self):
        self.cur.execute(f"select r.mat_referente, m.nome,m.cognome,m.matricola from ospedale.referente r inner join ospedale.medico m on r.mat_medico = m.matricola")
        res = self.cur.fetchall()
        resdict = {}
        for x in res:
            key = x[0]
            value = {
                "Nome": x[1],
                "Cognome": x[2],
                "Matricola": x[3] 
            }
            y = resdict.get(key)
            if y is None:
                resdict[key] = [value]
            else:
                y.append(value)
        return (sorted(resdict.items()))

    def __del__(self):
        self.connection.commit()
        self.cur.close()
        self.connection.close() 
    

@app.get("/referente_per_matricola")
def get_data():
    omg = DBUtility()
    risultato = omg.prima_query('M001')
    return (risultato)


@app.get("/conta_di_ospedali_per_reparto")
def get_data():
    omg = DBUtility()
    risultato = omg.seconda_query('1')
    return {risultato}


@app.get("/medici_per_referente")
def get_data():
    omg = DBUtility()
    dizionario = omg.terza_query()
    return dizionario
    