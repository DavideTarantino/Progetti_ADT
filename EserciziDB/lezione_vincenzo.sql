/* 1.Trovare i clienti che hanno effettuato più di 3 noleggi.
Replicare in 2 modi. */

select count(0) as numero_di_noleggi_effettuati, n.matricola
from autonoleggio.noleggio n
group by n.matricola
having count(0) > 3


select matricola, numero_di_noleggi_effettuati 
from (
	select count(0) as numero_di_noleggi_effettuati, matricola
	from autonoleggio.noleggio n
	group by n.matricola
) 
where numero_di_noleggi_effettuati > 3


/* 2.Classificare i clienti in base al numero di noleggi, ordinandoli dal più alto al più basso */

 select count(0) as conto,
 matricola,
 dense_rank () over (order by count(0) desc)as posizione   
 from autonoleggio.noleggio
 group by matricola


/* 3.Aggiungere una colonna che indica il livello del cliente in base al numero di noleggi. */

select n.matricola, count(0) as numero_noleggi_effettuati,
case 
	when (dense_rank () over (order by count(0) desc)) between 5 and 6 then 'bronze'
	when (dense_rank () over (order by count(0) desc)) between 3 and 4 then 'silver'
	when (dense_rank () over (order by count(0) desc)) between 1 and 2 then 'gold'
end
from autonoleggio.noleggio n
group by matricola


/* 4.Per ogni noleggio di un cliente, mostra la data di ritiro e la data di ritiro del noleggio precedente */

select matricola, data_ritiro, lag(data_ritiro, 2) over (partition by matricola order by data_ritiro) as data_di_ritiro_precedente
from autonoleggio.noleggio 
order by matricola


/* 5.Trovare per ogni classe di auto quella con più noleggi usando delle with */

with prova as (
	select c.categoria, count(0) as numero_noleggi
	from autonoleggio.noleggio n
	inner join autonoleggio .automobile a on n.targa = a.targa
	inner join autonoleggio.classe c on a.id_classe = c.id_classe
	group by c.categoria
	order by numero_noleggi desc
	limit 1
)

select * from prova


/* 6.Calcolare il tempo medio di noleggio effettivo per ogni categoria di auto (classe), includendo solo noleggi conclusi
 e mostrare solo le classi con media superiore a 5 giorni. */

 with noleggi_conclusi as (
	select * from autonoleggio.noleggio n 
	where data_effettiva is not Null
)


select *
from (
	select c.categoria, avg(nc.data_effettiva - nc.data_ritiro) as tempo_medio_noleggio
	from noleggi_conclusi nc
	inner join autonoleggio .automobile a on nc.targa = a.targa
	inner join autonoleggio.classe c on a.id_classe = c.id_classe
	group by c.categoria
)
where tempo_medio_noleggio > (17.5)


/*  7. Per ogni terminal, calcola:
il numero totale di auto presenti
il numero totale di noleggi effettuati tramite quel terminal
il numero di noleggi ancora attivi */

with auto_per_terminal as (
	select count(0) as numero_di_automobili,t.id_terminal
	from autonoleggio.automobile a 
	inner join autonoleggio.terminal t on a.id_terminal = t.id_terminal
	group by t.id_terminal 
),

noleggi_attivi as (
	select id_terminal,count(0) as noleggi_attivi from autonoleggio.noleggio n 
	where data_effettiva is not null
	group by id_terminal
),

subtotale as (
	select n.id_terminal, apt.numero_di_automobili, count(0) as numero_di_noleggi
	from autonoleggio.noleggio n 
	inner join auto_per_terminal apt on apt.id_terminal = n.id_terminal
	group by n.id_terminal, apt.numero_di_automobili
)

select st.id_terminal, st.numero_di_automobili, st.numero_di_noleggi, na.noleggi_attivi
from  noleggi_attivi na
inner join subtotale st on st.id_terminal = na.id_terminal
group by st.id_terminal,st.numero_di_automobili, st.numero_di_noleggi, na.noleggi_attivi



/* 8.Per ogni noleggio, calcola il ritardo in giorni rispetto alla data di consegna prevista , 
mostra solo i noleggi con ritardo > 0, e classifica il ritardo in:
“Leggero” (1-3 giorni)
“Moderato” (4-7 giorni)
“Grave” (>7 giorni) */

select id_noleggio, ritardo,
case
	when ritardo between 1 and 2 then 'Leggero'
	when ritardo between 3 and 4 then 'Moderato'
	when ritardo between 4 and 6 then 'Grave'
	when ritardo > 6 then 'denuncia in arrivo...'
end as gravita_del_ritardo
from ( 
	select n.id_noleggio,
	case
		when data_effettiva is null then (CURRENT_DATE::date - n.data_consegna_prevista)
		else (n.data_effettiva - n.data_consegna_prevista)
	end	as ritardo
	from autonoleggio.noleggio n
)
where ritardo > 0
