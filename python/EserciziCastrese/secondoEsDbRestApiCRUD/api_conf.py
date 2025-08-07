from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import db_utility as dbu

app = FastAPI()

d = dbu.DBUtility()

@app.get("/referente_per_matricola")
def get_data():
    risultato = d.prima_query('M001')
    return (risultato)

@app.get("/conta_di_ospedali_per_reparto")
def get_data():
    risultato = d.seconda_query('1')
    return {risultato}

@app.get("/medici_per_referente")
def get_data():
    dizionario = d.terza_query()
    return dizionario

@app.get('/home')
def home():
    html_content = """
    <html>
        <head>
            <h1>Benvenuto</h1>
        </head>
    </html>
    """
    return HTMLResponse(content=html_content, status_code=200)
