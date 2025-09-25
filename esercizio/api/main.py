#IMPORT GENERICI
from fastapi import FastAPI,Response
from fastapi.responses import JSONResponse
import json
import config
import uvicorn
from datetime import datetime

#IMPORT UTENTI
from models.utenti import Utenti_insert
from services.insert_utenti_host import inserimento_utente
from services.read_utenti import lettura_utenti 
from services.delete_utenti_host import cancellazione_utente
from services.update_utenti import aggiornamento_utente

#IMPORT SALE
from models.sale import Sale
from services.read_sale import lettura_sale
from models.sale import SaleUpdate
from services.read_sale import lettura_sale
from services.update_sale import modifica_sala
from services.delete_sala import cancellazione_sala
from services.insert_sala import inserimento_sala
 
#IMPORT PRENOTAZIONI
from services.checkout import checkout_prenotazione
from services.read_prenotazioni import lettura_prenotazioni
from services.update_prenotazioni import modifica_prenotazione
from models.prenotazioni import Prenotazioni,PrenotazioniU,PrenotazioniInsert
from services.insert_prenotazione import inserimento_prenotazione
from services.delete_prenotazione_host import cancellazione_prenotazione
from services.delete_prenotazione_utente import cancellazione_prenotazione_utente

#IMPORT EMAIL
from models.email import EmailU
from services.read_email import lettura_email
from services.delete_email import cancellazione_email
from services.update_email import modifica_email
from services.insert_email import inserimento_email

#IMPORT AUDIT
from models.audit import Audit
from services.read_audit import lettura_audit

#IMPORT SMTP
from services.conf_sender import conf_sender

app = FastAPI()

#API UTENTE

@app.get("/utenti/{cf}")
def get_utenti(cf: str):
    return_value = lettura_utenti(cf)
    if return_value == 'non esiste':
        return JSONResponse(status_code=404, content={"error": f"risorsa con cf {cf} non trovata"})
    elif return_value == 'errore':
        return JSONResponse(status_code=500, content={'error':'Errore'})
    else:
        return return_value
    
@app.get("/sale/{cod_sala}")
def get_sale(cod_sala):
<<<<<<< Updated upstream
    try: 
        return_value = lettura_sale(cod_sala)
        if return_value is None:
            return JSONResponse(status_code=404, content={"error": f"risorsa con cod_sala {cod_sala} non trovata"}) 
        else:
           return return_value 
    except Exception as e:
        print(e)
=======
    return_value = lettura_sale(cod_sala)
    if return_value == 'non esiste':
        return JSONResponse(status_code=404, content={"error": f"Sala con codice: '{cod_sala}' non trovata"})
    elif return_value == 'errore':
>>>>>>> Stashed changes
        return JSONResponse(status_code=500, content={'error':'Errore'})

@app.get("/prenotazioni")
def get_prenotazioni(codice_prenotazioni: str = None):
    return_value = lettura_prenotazioni(codice_prenotazioni)
    if return_value == 'non esiste':
        return JSONResponse(status_code=404, content={"error": f"Prenotazione con codice: '{codice_prenotazioni}' non trovata"})
    elif return_value == 'errore':
        return JSONResponse(status_code=500, content={'error':'Errore'})
    else:
        return return_value
    
@app.get("/audit")
def get_eventi(operazione: str = None, created_at: datetime=None):
    return_value = lettura_audit(operazione,created_at)
    if return_value == 'non esiste':
        return JSONResponse(status_code=404, content={"error": f"Nessun risultato trovato! Controllare che i dati inseriti siano corretti"})
    if return_value == "errore":
        return JSONResponse(status_code=500, content={"error": f"Server non raggiungibile"})
    else:
        return return_value

    
@app.get("/email/{email}")
def get_email(email):
    return_value = lettura_email(email)
    if return_value == 'non esiste':
        return JSONResponse(status_code=404, content={"error": f"risorsa con cf {email} non trovata"})
    elif return_value == 'errore':
        return JSONResponse(status_code=500, content={'error':'Errore'})
    else:
        return return_value
 
@app.post("/utenti")
def post_utente(item: Utenti_insert):
    return_value = inserimento_utente(item)
    if return_value is None or return_value == "errore":
        return JSONResponse(status_code=500, content={"error": "Il server non è raggiungibile"})
    if return_value == "utente_presente":
        return JSONResponse(status_code=409, content={"error": f"L'utente che stai cercando di inserire è gia presente"})
    if return_value == "utente_riattivato":
        return JSONResponse(status_code=200, content={"message": f"L'utente è stato riattivato"})
    else:
        return JSONResponse(status_code=200, content={"message": f"dati inseriti correttamente, risorsa con id: {return_value}"})
    
@app.post("/sala")
def post_sala(item:Sale):
    try:
        inserimento_sala(item)
        return JSONResponse(status_code=200, content={"message": "Sala inserita con successo!"})
    except Exception as e:
        print(e)
        return JSONResponse(status_code=500, content={"error": "Il server non è raggiungibile"})
    
@app.post("/email")
def post_email(item: EmailU):
    return_value = inserimento_email(item)
    if return_value is None or return_value == "errore" or return_value== 'errore query':
        return JSONResponse(status_code=500, content={"error": "Il server non è raggiungibile"})
    else:
        return JSONResponse(status_code=200, content={"message": "email aggiunta con successo"})
    
@app.post("/prenotazione")
def post_prenotazione(item: PrenotazioniInsert):
    return_value = inserimento_prenotazione(item)
    if return_value == "errore_query":
        return JSONResponse(status_code=500, content={"error": "Siamo spiacenti ma c'è stato un errore nel server"})
    if return_value == "errore_presenza":
        return JSONResponse(status_code=401, content={"error": "L'untente che sta cercando di eseguire la prenotazione non è esistente o non è attivo"})
    if return_value == "nessun_risultato_trovato":
        return JSONResponse(status_code=409, content={"error": "Impossibile eseguire la prenotazioine per la sala con i parametri da te inseriti, non e stata trovata nessuna sala con una corrispondenza migliore, per favore prova data/fascia oraria"})
    if return_value == "campi non inseriti":
        return JSONResponse(status_code=422, content={"error": "Attenzione! Uno o piu campi sono stati lasciati vuoti, correggi e riprova!"})
    if return_value == "ins_non_valido":
        return JSONResponse(status_code=400, content={"error": "Uno o più campi inseriti non risultano validi, per favore correggi e riprova"})
    if return_value[0] == "sala_occupata":
        return Response(status_code=401,  content=(f"La sala che stai cercando di prenotare non corrisponde ai parametri da te inseriti ti consigliamo questa sala: {return_value[1]}"))
    if return_value == "prenotato_con_successo":
        return JSONResponse(status_code=200, content={"message": "Prenotazione registrata con successo!"})
        

@app.put("/checkout/{cod_prenotazione}")
def checkout_pren(cod_prenotazione):
    return_value = checkout_prenotazione(cod_prenotazione)
    if return_value == "prenotazione 404":
        return JSONResponse(status_code=404, content={"message": f"Errore! Prenotazione insesistente"})
    if return_value == "utente 404":
        return JSONResponse(status_code=404, content={"message": f"Errore! Utente insesistente"})
    if return_value == "checkout gia effettuato":
        return JSONResponse(status_code=208, content={"message": f"Checkout già effettuato"})
    if return_value == "checkout effettuato":
        return JSONResponse(status_code=200, content={"message": f"Checkout effettuato con successo"})
    else:
        return JSONResponse(status_code=500, content={"error": "Il server non è raggiungibile"})

@app.put("/sale/{cod_sale}")
def put_sale(item:SaleUpdate,cod_sale):
    return_value = modifica_sala(item,cod_sale)
    if return_value is None:
        return JSONResponse(status_code=204, content={"message": "nessuna modifica effettuata"})
    if return_value is not None:
        return JSONResponse(status_code=200, content={"message": f"dati modificati correttamente, risorsa con id: {return_value}"})
    else:
        return JSONResponse(status_code=500, content={"error": "il server non è raggiungibile"})
    
    
@app.put("/email/{id_email}")
def put_sale(item:EmailU,id_email):
    return_value = modifica_email(item,id_email)
    if return_value is None:
        return JSONResponse(status_code=204, content={"message": "nessuna modifica effettuata"})
    if return_value is not None:
        return JSONResponse(status_code=200, content={"message": f"dati modificati correttamente, risorsa con id: {return_value}"})
    else:
        return JSONResponse(status_code=500, content={"error": "il server non è raggiungibile"})
    
    
@app.put("/prenotazioni/{cod_prenotazione}")
def put_prenotazione(item:PrenotazioniU,cod_prenotazione):
    return_value = modifica_prenotazione(item,cod_prenotazione)
    if return_value is None:
        return JSONResponse(status_code=204, content={"message": "nessuna modifica effettuata"})
    if return_value is not None:
        return JSONResponse(status_code=200, content={"message": f"dati modificati correttamente, risorsa con id: {return_value}"})
    else:
        return JSONResponse(status_code=500, content={"error": "il server non è raggiungibile"})
    
@app.put("/utenti/{cf}")
def put_utenti(item:Utenti_insert, cf):
    return_value = aggiornamento_utente(item, cf)
    if return_value == "utente 404":
        return JSONResponse(status_code=404, content={"message": "Errore! l'utente che stai cercando di modificare non esiste!"})
    elif return_value == "nessun update":
        return JSONResponse(status_code=202, content={"message": "Nessuna modifica apportata"})
    elif return_value == "utente modificato":
        return JSONResponse(status_code=200, content={"message": f"utente modificato con cf = {cf}"})
    else:
        return JSONResponse(status_code=500, content={"error": "Il server non è raggiungibile"})

@app.delete("/sala/{cod_sala}")
def del_sala(cod_sala):
    return_value = cancellazione_sala(cod_sala)
    if return_value == 'DELETE 0':
        return JSONResponse(status_code=404, content={"message": f"Errore! la sala che stai cercando di eliminare non esiste!"})
    if return_value is not None and return_value != 'DELETE 0':
        return JSONResponse(status_code=200, content={"message": f"Sala eliminata correttamente!"})
    else:
        return JSONResponse(status_code=500, content={"error": "Il server non è raggiungibile"})
 
@app.delete("/prenotazione/{cod_prenotazione}")
def del_prenotazione(cod_prenotazione):
    return_value = cancellazione_prenotazione(cod_prenotazione)
    if return_value == "prenotazione 404":
        return JSONResponse(status_code=404, content={"message": f"Errore! la prenotazione che stai cercando di annullare non esiste!"})
    if return_value == "utente 404":
        return JSONResponse(status_code=404, content={"message": f"Errore! l'Utente che ha prenotato non esiste!"})
    if return_value == "Gia eliminata":
        return JSONResponse(status_code=208, content={"message": f"Prenotazione già annullata!"})
    if return_value == "prenotazione cancellata":
        return JSONResponse(status_code=200, content={"message": f"Prenotazione annullata correttamente!"})
    else:
        return JSONResponse(status_code=500, content={"error": "Il server non è raggiungibile"})
    
@app.delete("/prenotazione/{cod_prenotazione}")
def del_prenotazione(cod_prenotazione):
    return_value = cancellazione_prenotazione_utente(cod_prenotazione)
    if return_value == "prenotazione 404":
        return JSONResponse(status_code=404, content={"message": f"Errore! la prenotazione che stai cercando di annullare non esiste!"})
    if return_value == "utente 404":
        return JSONResponse(status_code=404, content={"message": f"Errore! l'Utente che ha prenotato non esiste!"})
    if return_value == "Gia eliminata":
        return JSONResponse(status_code=208, content={"message": f"Prenotazione già annullata!"})
    if return_value == "prenotazione cancellata":
        return JSONResponse(status_code=200, content={"message": f"Prenotazione annullata correttamente!"})
    else:
        return JSONResponse(status_code=500, content={"error": "Il server non è raggiungibile"})
 
@app.delete("/email/{id_email}")
def del_email(id_email):
    return_value = cancellazione_email(id_email)
    if return_value == 'DELETE 0':
        return JSONResponse(status_code=404, content={"message": f"Errore! l'email che stai cercando di eliminare non esiste!"})
    if return_value is not None and return_value != 'DELETE 0':
        return JSONResponse(status_code=200, content={"message": f"email eliminata correttamente!"})
    else:
        return JSONResponse(status_code=500, content={"error": "Il server non è raggiungibile"})
   
@app.delete("/utente/{cf}")
def del_utente(cf):
    return_value = cancellazione_utente(cf)
    if return_value == 'UPDATE 0':
        return JSONResponse(status_code=404, content={"message": f"Errore! l'utenza che stai cercando di disattivare non esiste!"})
    if return_value is not None and return_value != 'UPDATE 0' and return_value != 'Gia Eliminato':
        return JSONResponse(status_code=200, content={"message": f"Utenza disattivata correttamente!"})
    if return_value is not None and return_value == 'Gia Eliminato':
        return JSONResponse(status_code=208, content={"message": f"Utenza già disattivata!"})
    else:
        return JSONResponse(status_code=500, content={"error": "Il server non è raggiungibile"})

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app,host=config.API_HOST,port=config.API_PORT)