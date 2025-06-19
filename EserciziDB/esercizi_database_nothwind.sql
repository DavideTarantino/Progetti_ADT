--Elenca tutti i prodotti con il loro nome e prezzo.
select product_name, unit_price 
from products

--Mostra i clienti che vivono in Germany.
select customer_id , country
from customers  
where country = 'Germany'

--Ordina i dipendenti in base alla data di assunzione (hire_date), dal più recente al più vecchio.
select employee_id, first_name, last_name, hire_date 
from employees
order by hire_date desc

--Trova i prodotti con un prezzo maggiore di 30.
select product_name, unit_price
from products 
where unit_price > 30

--Seleziona solo i primi 10 clienti ordinati per nome.
select customer_id, contact_name
from customers 
order by contact_name 
limit 10

--Mostra gli ordini con il nome del cliente e la data dell’ordine.
select concat('l ordine numero: ',o.order_id ,'è stato effettuato in dal/la cliente: ',c.contact_name ,'in data: ',o.order_date) as "descrizione ordine"
from orders o
inner join customers c on o.customer_id = c.customer_id

--Cerca i clienti il cui nome contiene la parola "market" (case insensitive).
select company_name
from customers c 
where lower(company_name) like lower('%market%')

--Trova i prodotti con la rispettiva categoria (category_name).
select p.product_name, c.category_name
from products p 
inner join categories c on p.category_id = c.category_id 

--Mostra gli ordini con il nome del dipendente che li ha gestiti.
select o.order_id, p.product_name, e.first_name ,e.last_name 
from orders o 
inner join employees e on o.employee_id = e.employee_id
inner join order_details od on o.order_id = od.order_id
inner join products p on od.product_id = p.product_id

--Conta quanti prodotti sono forniti da ciascun fornitore (supplier).
select s.company_name,count(p.product_id)
from products p 
inner join suppliers s on p.supplier_id = s.supplier_id 
group by s.company_name 


--Fatto con  la PARTITION
select s.company_name, p.quantity_per_unit,
rank() over(partition by s.company_name 
order by p.quantity_per_unit)
from products p 
inner join suppliers s on p.supplier_id = s.supplier_id 
group by (s.company_name, p.quantity_per_unit) 


--Calcola il numero totale di ordini per ogni cliente.
select c.contact_name,c.company_name, count(o.order_id)
from orders o
inner join customers c on o.customer_id = c.customer_id
group by (c.contact_name,c.company_name)


--Trova la media dei prezzi dei prodotti per ogni categoria.
select c.category_name, AVG(p.unit_price) as "prezzo medio"
from categories c 
inner join products p on c.category_id = p.category_id
group by (c.category_name )


--Mostra i dipendenti con il numero di territori a loro assegnati.
select concat(e.last_name,'_',e.first_name) as "nome e cognome del dipendente", COUNT(t.territory_id) as "numero di territori assegnati"
from employees e 
inner join employee_territories t on e.employee_id = t.employee_id
group by (e.first_name, e.last_name)