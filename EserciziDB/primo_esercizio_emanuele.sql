/* Dalla tabella della contabilità estrarre le seguenti informazioni raggruppate per
-numerotessera 
-DATAASSOCIAZIONE


ESTRARRE:

-NUMEROTESSERA

-DATAASSOCIAZIONE

-rateo

-mesiRateo  (il dato deve essere nel formato double)

-valore massimo ALIQUOTA (il dato deve essere nel formato double)

-somma dei valori AliquotaACI arrotondati con 2 decimali (il dato deve essere nel formato double)

-valore massimo prezzocamp_soc (il dato deve essere nel formato double)

-somma dei valori prezzocamp_soc arrotondati con 2 decimali (il dato deve essere nel formato double)

-valore massimo prezzovendita (il dato deve essere nel formato double)

-somma dei valori prezzovendita arrotondati con 2 decimali (il dato deve essere nel formato double)

-valore massimo (massimo margine)  di prezzovendita decurtato dei valori di importoscontomov e 
aliquota arrotondati con 2 decimali  ((il dato deve essere nel formato double)

-somma dei valori (margine) di prezzovendita decurtato dei valori di importoscontomov e aliquota e arrotondati con 2 decimali  (il dato deve essere nel formato double)

-valore massimo (massimo incasso netto)  di prezzovendita decurtato dei valori di importoscontomov  arrotondati con 2 decimali  ((il dato deve essere nel formato double)

-somma dei valori (incasso netto) di prezzovendita decurtato dei valori di importoscontomov e arrotondati con 2 decimali  (il dato deve essere nel formato double)

-valore categoria (tutti i valori sono uguali in base al raggruppamento)

-count delle righe
 
I dati devono essere filtrati per 
-tipooperazione 
e bisogna considerare solo le tessere con valori NUOVO - RINNOVO - ANNULLAMENTO */


select 
	"NUMEROTESSERA",
	"DATAASSOCIAZIONE",
	max("RATEO") as rateo,
	max("MESIRATEO") as mesi_rateo,
	max("ALIQUOTA") as valore_massimo_aliquota,
	round(sum(cast("ALIQUOTA" as decimal)),2) as somma_delle_aliquote,
	max(cast("PREZZOCAMP_SOC" as decimal)) as valore_massimo_di_prezzocamp_soc,
	round(sum(cast("PREZZOCAMP_SOC" as decimal)),2) as somma_di_prezzocamp_soc,
	MAX(cast("PREZZOVENDITA" as decimal)) as prezzovendita_massimo,
	round(sum(cast("PREZZOVENDITA" as decimal)),2) as somma_di_prezzovendita,
	round(MAX(cast("PREZZOVENDITA" as decimal) - cast("IMPORTOSCONTOMOV" as decimal) - cast("ALIQUOTA" as decimal)),2) as prezzovendita_massimo_margine,
	round(SUM(cast("PREZZOVENDITA" as decimal) - cast("IMPORTOSCONTOMOV" as decimal) - cast("ALIQUOTA" as decimal)),2) as somma_dei_valori_margine,
	round(MAX(cast("PREZZOVENDITA" as decimal) - cast("IMPORTOSCONTOMOV" as decimal)),2) as massimo_incasso_netto,
	round(sum(cast("PREZZOVENDITA" as decimal) - cast("IMPORTOSCONTOMOV" as decimal)),2) as incasso_netto,
	max("CATEGORIA") as valore_categoria,
	COUNT(*) as count_delle_righe
		from contabilita
			where "TIPOOPERAZIONE" in ('NUOVO', 'RINNOVO', 'ANNULLAMENTO')
			group by ("NUMEROTESSERA", "DATAASSOCIAZIONE") 



/* Esercizio 2:
A parità di numero tessera estrarre anno associazione, anno precedente associazione, differenza tra prezzovendita anno corrente - prezzovendita anno precedente.
Nel caso non è presente l'anno precedente scrivere il valore (ANNO NON TROVATO) */

SELECT
	"NUMEROTESSERA",	
	EXTRACT(YEAR FROM CAST("DATAASSOCIAZIONE" AS DATE)) AS anno_associazione,
	CASE
		WHEN (EXTRACT(YEAR FROM LAG(CAST("DATAASSOCIAZIONE" AS DATE)) OVER (PARTITION BY "NUMEROTESSERA" ORDER BY CAST("DATAASSOCIAZIONE" AS DATE)))) IS NULL
			THEN 'ANNO NON TROVATO'
		ELSE EXTRACT(YEAR FROM LAG(CAST("DATAASSOCIAZIONE" AS DATE)) OVER (PARTITION BY "NUMEROTESSERA" ORDER BY CAST("DATAASSOCIAZIONE" AS DATE)))::varchar
	END AS data_associazione_precedente,
	"DATAASSOCIAZIONE",
	"DATASCADENZA",
	"DATAREGISTRAZIONE"
FROM contabilita;


/* Esercizio 3: 

Il periodo di associazione di una tessera dura generalmente un anno, calcolare se la durata di una tessera dura 1 anno oppure < 1 anno, 

la colonna da calcolare si chiama "rateo" e contiene "0" nel primo caso altrimenti "1"

Esempio di come viene conteggiato un anno intero:

dataassociazione ='2022-05-15'  

datascadenza = '2023-05-31'
 
Esempio di un rateo (durata minore di 1 anno):

dataassociazione ='2022-05-15'  

datascadenza = '2023-03-25' */

select 
	"NUMEROTESSERA",
	cast("DATAASSOCIAZIONE" as date),
	cast("DATASCADENZA" as date),
	(cast("DATASCADENZA" as date) - (cast("DATAASSOCIAZIONE" as date)))/30 as durata_tessera,
	case
		when (cast("DATASCADENZA" as date) - (cast("DATAASSOCIAZIONE" as date)))/30 > (12) then 1
		else 0
	end
from contabilita c 