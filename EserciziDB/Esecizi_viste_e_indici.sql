/* Qui creao una vista, chiamata "OrdiniEconimici" nella quale vengono immagazzinati gli ordini con un prezzo inferiore a 20 */
create view OrdiniEconomici as
select product_name, unit_price
from products
where unit_price <= 20

/* ora posso quindi selezionare la vista come se fosse una vera e propria tabella  */
select * from OrdiniEconomici

/* Voglio fare una select con una condizione */
select o.product_name, o.prezzo_unita
from ordinieconomici o 
where o.prezzo_unita < 10


/* Qui creo una seconda vista che prende i dati da piu tabelle per avere tutti gli ordini provenienti dalla Germania  */
create view OrdiniDallaGermania as
select p.product_name,od.quantity,c.country
from products p
inner join order_details od on p.product_id = od.product_id
inner join orders o on od.order_id = o.order_id
inner join customers c on o.customer_id = c.customer_id
where c.country = 'Germany'


/* Qui creo un indice  */
create index prova 
on customers(company_name, contact_name)

/* qui seleziono la tabella degli indici  */
select * from pg_indexes

/* qui elimino un index */
DROP index IF exists public

/* con questo codice posso vedere quanto tempo dura l'elaborazione di una query */
explain analyze select * from customers where company_name = 'Rattlesnake Canyon Grocery' and contact_name = 'Paula Wilson'