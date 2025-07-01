import config as conf
import file_reader as fr
import db_utility as dbu
import os


class Query():
    def __init__(self):
        pass

    def query_executor(self):
        for x in conf.list_tabelle:
            percorsi = [os.path.join(f'sql/create_{x}.sql'),os.path.join(f'sql/insert_{x}.sql')]
            for x in percorsi:
                f = fr.SQLReader(x)
                qr = f.query_reader()
                d = dbu.DBUtility()
                d.db_querys(qr)


if __name__ == '__main__':
    #q = Query()
    #q.query_executor()

    d = dbu.DBUtility()
    print(d.prima_query('M001'))
    print(f'il numero di reparti per la specializzazione scelta e: {d.seconda_query('1')}')
    print(d.terza_query())

