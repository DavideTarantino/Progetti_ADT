#CREAZIONE DEI KPI

"""KPI 1: Prodotti più e meno venduti (per volume)"""
	select p.nome, sum(do2.quantita) as numero_vendite
	from prodotti p 
	inner join dettagli_ordine do2 on p.id = do2.id_prodotto
	group by p.nome
	order by numero_vendite desc

"""KPI 2: Prodotti con ricavi maggiori e minori"""
	select p.nome, sum(do2.prezzo_unitario * do2.quantita) as ricavi_totali
	from prodotti p
	inner join dettagli_ordine do2 on p.id = do2.id_prodotto
	group by p.nome
	order by ricavi_totali desc

"""KPI 3: Paesi con più vendite per prodotto"""
	select c.paese, p.nome, sum(do2.quantita) as numero_vendite
	from prodotti p
	inner join dettagli_ordine do2 on p.id = do2.id_prodotto
	inner join ordini o on do2.id_ordine = o.id
	inner join clienti c on o.id_cliente = c.id
	group by c.paese, p.nome
	order by p.nome, numero_vendite desc

"""KPI 4: Volume mensile delle vendite"""
	select extract(month from o.data_ordine) as mese, sum(do2.quantita) as numero_vendite
	from ordini o 
	inner join dettagli_ordine do2 on o.id = do2.id_ordine
	group by mese
	order by mese asc

"""KPI 5: Ricavi mensili"""
	select extract(month from o.data_ordine) as mese, sum(do2.prezzo_unitario * do2.quantita) as ricavi
	from ordini o 
	inner join dettagli_ordine do2 on o.id = do2.id_ordine
	group by mese
	order by mese asc

"""KPI 6: Ricavi mensili per prodotto"""
	select extract(month from o.data_ordine) as mese, p.nome, sum(do2.prezzo_unitario * do2.quantita) as ricavi
	from prodotti p
	inner join dettagli_ordine do2 on p.id = do2.id_prodotto
	inner join ordini o on do2.id_ordine = o.id
	group by mese, p.nome
	order by p.nome

"""Creazione di una vista per la reportistica degli ordini per paese Creare una vista che mostra il volume e il valore degli ordini effettuati dai clienti, nascondendo i loro nomi e mostrando solo l’ID cliente e il paese."""
	create view ordini_clienti as
	select c.id, c.paese, count(o.id) numero_ordini, sum(do2.quantita) as somma_quantita, sum(do2.quantita * do2.prezzo_unitario) as valore_totale
	from clienti c
	inner join ordini o on c.id = o.id_cliente
	inner join dettagli_ordine do2 on o.id = do2.id_ordine
	group by c.id
	order by c.id

	select * from ordini_clienti

"""VISTA 2 – Ricavi mensili aggregati per paese"""
	create view ricavi_mensili_paesi as 
	select c.paese,extract(month from o.data_ordine) as mese, sum(do2.prezzo_unitario * do2.quantita) as ricavi
	from ordini o 
	inner join dettagli_ordine do2 on o.id = do2.id_ordine
	inner join clienti c on c.id = o.id_cliente
	group by c.paese, mese
	order by mese asc

	select * from ricavi_mensili_paesi

"""VISTA 3 – Prodotti venduti almeno 5 volte"""
	create view prodotti_venduti_venti_volte as 
	select *
	from(
		select p.nome, sum(do2.quantita) as numero_vendite
		from prodotti p 
		inner join dettagli_ordine do2 on p.id = do2.id_prodotto
		group by p.nome
		order by numero_vendite desc
	)
	where numero_vendite > 100

	select * from prodotti_venduti_venti_volte

"""--VISTA 4 – Top 3 prodotti per ricavi totali"""
	create view top_tre as 
	select p.nome, sum(do2.prezzo_unitario * do2.quantita) as ricavi_totali
	from prodotti p
	inner join dettagli_ordine do2 on p.id = do2.id_prodotto
	group by p.nome
	order by ricavi_totali desc
	limit 3

	select * from top_tre

"""VISTA 5 – Volume venduto per categoria prodotto (senza dettagli di prezzo)"""
	create view prod_per_cat as 
	select p.categoria, sum(do2.quantita) as numero_vendite
	from prodotti p 
	inner join dettagli_ordine do2 on p.id = do2.id_prodotto
	group by p.categoria
	order by numero_vendite desc

	select * from prod_per_cat

"""Esercizio : Individuare i clienti che hanno speso più della media complessiva"""
	with spc as(
		select c.id,c.paese, sum(do2.prezzo_unitario * do2.quantita) as totale_speso
		from clienti c
		inner join ordini o on c.id = o.id_cliente
		inner join dettagli_ordine do2 on o.id = do2.id_ordine
		group by c.id
		),
		
		media as(
			select avg(spc.totale_speso) as media_totale
			from spc
		)
		
		select spc.id, spc.paese, spc.totale_speso, (round(spc.totale_speso - media.media_totale, 2)) as differenza
		from spc, media
		where spc.totale_speso > media.media_totale
		order by spc.totale_speso desc

	
""" Clienti sopra la media annuale con analisi del mese di picco"""
	with spesa_totale as(
			select c.id, c.paese,sum(do2.prezzo_unitario * do2.quantita) as spesa_totale
			from clienti c 
			inner join ordini o on c.id = o.id_cliente
			inner join dettagli_ordine do2 on o.id = do2.id_ordine	
			group by c.id
		),
		
		media_mensile as (
			select id, paese,anno, round(avg(spesa_cliente_mensile), 2) as media_mensile
			from (
				select c.paese, extract(month from o.data_ordine) as mese,extract(year from o.data_ordine) as anno,o.id_cliente as id,sum(do2.prezzo_unitario * do2.quantita) as spesa_cliente_mensile
				from clienti c 
				inner join ordini o on c.id = o.id_cliente
				inner join dettagli_ordine do2 on o.id = do2.id_ordine
				where o.data_ordine is not null
				group by mese, o.id_cliente, c.paese, anno
			) as spese_clienti
			group by paese, anno, id
		),
		spesa_maggiore as(
			select c.id, extract(month from o.data_ordine) as mese, extract(year from o.data_ordine) as anno,sum(do2.prezzo_unitario * do2.quantita) as spesa_maggiore,
				rank() over (partition by c.id order by sum(do2.prezzo_unitario * do2.quantita) desc) as top
			from clienti c 
			inner join ordini o on c.id = o.id_cliente
			inner join dettagli_ordine do2 on o.id = do2.id_ordine
			group by c.id, mese, anno
		),
		media_spesa_totale as(
			select round(avg(spesa_totale),2) as media_totale
			from spesa_totale
		)
		
		
		select st.id, st.paese, st.spesa_totale, mm.media_mensile, (round(st.spesa_totale - mt.media_totale, 2)) as scostamento, sm.mese, sm.anno, sm.spesa_maggiore
		from spesa_totale as st
		inner join spesa_maggiore sm on st.id = sm.id and sm.top = 1
		inner join media_mensile mm on mm.id = st.id and sm.top = 1
		cross join media_spesa_totale mt
		where st.spesa_totale > mt.media_totale
		order by scostamento desc