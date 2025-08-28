-- Create tabelle

create table macchinette (
	id serial primary key,
	indirizzo varchar(255),
	coordinate varchar(255)
);

create table cassette (
	id serial primary key,
	id_macchinetta int not null,
	totale_euro numeric not null check (totale_euro >= 0),
	quantita_monete_2 int not null check (quantita_monete_2 >= 0),
	quantita_monete_1 int not null check (quantita_monete_1 >= 0),
	quantita_monete_050 int not null check (quantita_monete_050 >= 0),
	quantita_monete_020 int not null check (quantita_monete_020 >= 0),
	quantita_monete_010 int not null check (quantita_monete_010 >= 0),
	foreign key (id_macchinetta) references macchinette(id)
);

create table prodotti (
    id serial primary key,
    codice_articolo text not null unique,
    nome text not null,
    prezzo_cent int not null check (prezzo_cent >= 0),
    attivo int not null default 1,
    creato_il timestamp not null default CURRENT_TIMESTAMP
);

create table giacenze (
	id serial primary key,
    prodotto_id int,
    id_macchinetta int, 
    quantita int not null default 0 check (quantita >= 0),
    foreign key (prodotto_id) references prodotti(id),
    foreign key (id_macchinetta) references macchinette(id)
);

create table avvisi (
    id serial primary key,
    id_macchinetta integer,
    prodotto_id int not null,
    messaggio text not null,
    ts timestamp not null default CURRENT_TIMESTAMP,
    foreign key (prodotto_id) references prodotti(id),
    foreign key (id_macchinetta) references macchinette(id)
);

-- Triggers and Functions

create or replace function pippo_baudo()
returns trigger as $$
begin
	if new.prodotto_id is not null then
		if TG_OP = 'UPDATE' then
				insert into avvisi (id_macchinetta, prodotto_id, messaggio)
				values (new.id_macchinetta, new.prodotto_id, 
						case 
							when new.quantita > old.quantita
							then 'RICARICA'
							when new.quantita < old.quantita
							then 'VENDUTO'
							else 'INVARIATO'
						end
					);
				if new.quantita = 0 or new.quantita = 1 then
					insert into avvisi (id_macchinetta, prodotto_id, messaggio)
					values (new.id_macchinetta, new.prodotto_id, 
							case 
								when new.quantita = 0
								then 'PRODOTTO ESAURITO'
								when new.quantita = 1
								then 'PRODOTTO IN ESAURIMENTO'
								else 'INVARIATO'
							end
						);
				end if;
		elsif TG_OP = 'INSERT' then
			insert into avvisi (id_macchinetta, prodotto_id, messaggio)
			values (new.id_macchinetta, new.prodotto_id, 'NUOVO PRODOTTO');
		end if;
	end if;
	return new;
end;
$$ language plpgsql;

create or replace trigger pippo
after update or insert
on giacenze
for each row
execute function pippo_baudo();

create or replace function controllo_cassa()
returns trigger as $$
declare
    totale_cassa numeric;
begin
    totale_cassa := (new.quantita_monete_2 * 2)
        + (new.quantita_monete_1)
        + (new.quantita_monete_050 * 0.50)
        + (new.quantita_monete_020 * 0.20)
        + (new.quantita_monete_010 * 0.10);
 
    new.totale_euro := totale_cassa;
 
    if totale_cassa <= 10 and totale_cassa != 0 then
        insert into avvisi (id_macchinetta, messaggio)
        values (new.id_macchinetta, 'CASSA IN ESAURIMENTO');
    elsif totale_cassa = 0 then
        insert into avvisi (id_macchinetta, messaggio)
        values (new.id_macchinetta, 'CASSA ESAURITA');
    end if;
 
    return new;
end;
$$ language plpgsql;
 
create or replace trigger trg_cassa
before update
on cassette
for each row
execute function controllo_cassa();

-- Insert tabelle

insert into macchinette (indirizzo,coordinate) values
('Via Giacomo Leopardi', '40°50′09″N 14°14′55″E40°50′09″N'),
('Via Monte Napoleone', '45°28′01″N 9°11′24″E45°28′01″N, 9°11′24″E'),
('Via Dei Condotti', '41°53′35″N 12°28′58″E41°53′35″N');
 
insert into cassette (id_macchinetta, totale_euro, quantita_monete_2, quantita_monete_1,quantita_monete_050,quantita_monete_020,quantita_monete_010)
values
(1, 100, 20, 20, 40, 50, 100),
(2, 100, 20, 20, 40, 50, 100),
(3, 100, 20, 20, 40, 50, 100);
 
INSERT INTO prodotti (codice_articolo, nome, prezzo_cent, attivo) VALUES
('MRS-RED-20','Marlboro Rosse 20', 650, 1),
('MRS-GLD-20', 'Marlboro Gold 20', 650, 1),
('MRS-TCH-20', 'Marlboro Touch 20', 620, 1),
('MER-BLU-20', 'Merit Blu 20', 620, 1),
('CHE-BLU-20', 'Chesterfield Blue 20', 550, 1),
('PM-BLU-20', 'Philip Morris Blue 20', 550, 1),
('CAM-BLU-20', 'Camel Blue 20', 600, 1),
('WIN-BLU-20', 'Winston Blue 20', 550, 1),
('LKS-ORG-20', 'Lucky Strike Original 20', 550, 1),
('ROTH-BLU-20', 'Rothmans Blue 20', 530, 1),
('BH-GOLD-20', 'Benson & Hedges Gold 20', 650, 1),
('DIA-BLU-20', 'Diana Blu 20', 530, 1),
('MS-ORI-20', 'MS Originale 20', 530, 1),
('JPS-BLU-20', 'JPS Blue 20', 540, 1),
('GIT-FIL-20', 'Gitanes Filtre 20', 590, 1),
('KENT-BLU-20', 'Kent Blue 20', 650, 1),
('ELX-BLU-20', 'Elixyr Blue 20', 520, 1),
('DUC-RED-20', 'Ducal Red 20', 450, 1),
('FUT-BIA-20', 'Futura Bianca 20', 430, 1),
('ESSE-BLU-20', 'Esse Blue 20', 520, 1);
 
INSERT INTO giacenze (prodotto_id, id_macchinetta, quantita) VALUES
((SELECT id FROM prodotti WHERE codice_articolo = 'MRS-RED-20'), 1, 50),
((SELECT id FROM prodotti WHERE codice_articolo = 'MRS-GLD-20'), 1, 50),
((SELECT id FROM prodotti WHERE codice_articolo = 'MRS-TCH-20'), 1, 50),
((SELECT id FROM prodotti WHERE codice_articolo = 'MER-BLU-20'), 1, 40),
((SELECT id FROM prodotti WHERE codice_articolo = 'CHE-BLU-20'), 1, 30),
((SELECT id FROM prodotti WHERE codice_articolo = 'PM-BLU-20'), 1, 30),
((SELECT id FROM prodotti WHERE codice_articolo = 'CAM-BLU-20'), 1, 40),
((SELECT id FROM prodotti WHERE codice_articolo = 'WIN-BLU-20'), 1, 35),
((SELECT id FROM prodotti WHERE codice_articolo = 'LKS-ORG-20'), 1, 20),
((SELECT id FROM prodotti WHERE codice_articolo = 'ROTH-BLU-20'), 1, 25),
((SELECT id FROM prodotti WHERE codice_articolo = 'BH-GOLD-20'), 1, 20),
((SELECT id FROM prodotti WHERE codice_articolo = 'DIA-BLU-20'), 1, 15),
((SELECT id FROM prodotti WHERE codice_articolo = 'MS-ORI-20'), 1, 20),
((SELECT id FROM prodotti WHERE codice_articolo = 'JPS-BLU-20'), 1, 18),
((SELECT id FROM prodotti WHERE codice_articolo = 'GIT-FIL-20'), 1, 10),
((SELECT id FROM prodotti WHERE codice_articolo = 'KENT-BLU-20'), 1, 12),
((SELECT id FROM prodotti WHERE codice_articolo = 'ELX-BLU-20'), 1, 10),
((SELECT id FROM prodotti WHERE codice_articolo = 'DUC-RED-20'), 1, 8),
((SELECT id FROM prodotti WHERE codice_articolo = 'FUT-BIA-20'), 1, 5),
((SELECT id FROM prodotti WHERE codice_articolo = 'ESSE-BLU-20'), 1, 10),
((SELECT id FROM prodotti WHERE codice_articolo = 'MRS-RED-20'), 2, 50),
((SELECT id FROM prodotti WHERE codice_articolo = 'MRS-GLD-20'), 2, 50),
((SELECT id FROM prodotti WHERE codice_articolo = 'MRS-TCH-20'), 2, 50),
((SELECT id FROM prodotti WHERE codice_articolo = 'MER-BLU-20'), 2, 40),
((SELECT id FROM prodotti WHERE codice_articolo = 'CHE-BLU-20'), 2, 30),
((SELECT id FROM prodotti WHERE codice_articolo = 'PM-BLU-20'), 2, 30),
((SELECT id FROM prodotti WHERE codice_articolo = 'CAM-BLU-20'), 2, 40),
((SELECT id FROM prodotti WHERE codice_articolo = 'WIN-BLU-20'), 2, 35),
((SELECT id FROM prodotti WHERE codice_articolo = 'LKS-ORG-20'), 2, 20),
((SELECT id FROM prodotti WHERE codice_articolo = 'ROTH-BLU-20'), 2, 25),
((SELECT id FROM prodotti WHERE codice_articolo = 'BH-GOLD-20'), 2, 20),
((SELECT id FROM prodotti WHERE codice_articolo = 'DIA-BLU-20'), 2, 15),
((SELECT id FROM prodotti WHERE codice_articolo = 'MS-ORI-20'), 2, 20),
((SELECT id FROM prodotti WHERE codice_articolo = 'JPS-BLU-20'), 2, 18),
((SELECT id FROM prodotti WHERE codice_articolo = 'GIT-FIL-20'), 2, 10),
((SELECT id FROM prodotti WHERE codice_articolo = 'KENT-BLU-20'), 2, 12),
((SELECT id FROM prodotti WHERE codice_articolo = 'ELX-BLU-20'), 2, 10),
((SELECT id FROM prodotti WHERE codice_articolo = 'DUC-RED-20'), 2, 8),
((SELECT id FROM prodotti WHERE codice_articolo = 'FUT-BIA-20'), 2, 5),
((SELECT id FROM prodotti WHERE codice_articolo = 'ESSE-BLU-20'), 2, 10),
((SELECT id FROM prodotti WHERE codice_articolo = 'MRS-RED-20'), 3, 50),
((SELECT id FROM prodotti WHERE codice_articolo = 'MRS-GLD-20'), 3, 50),
((SELECT id FROM prodotti WHERE codice_articolo = 'MRS-TCH-20'), 3, 50),
((SELECT id FROM prodotti WHERE codice_articolo = 'MER-BLU-20'), 3, 40),
((SELECT id FROM prodotti WHERE codice_articolo = 'CHE-BLU-20'), 3, 30),
((SELECT id FROM prodotti WHERE codice_articolo = 'PM-BLU-20'), 3, 30),
((SELECT id FROM prodotti WHERE codice_articolo = 'CAM-BLU-20'), 3, 40),
((SELECT id FROM prodotti WHERE codice_articolo = 'WIN-BLU-20'), 3, 35),
((SELECT id FROM prodotti WHERE codice_articolo = 'LKS-ORG-20'), 3, 20),
((SELECT id FROM prodotti WHERE codice_articolo = 'ROTH-BLU-20'), 3, 25),
((SELECT id FROM prodotti WHERE codice_articolo = 'BH-GOLD-20'), 3, 20),
((SELECT id FROM prodotti WHERE codice_articolo = 'DIA-BLU-20'), 3, 15),
((SELECT id FROM prodotti WHERE codice_articolo = 'MS-ORI-20'), 3, 20),
((SELECT id FROM prodotti WHERE codice_articolo = 'JPS-BLU-20'), 3, 18),
((SELECT id FROM prodotti WHERE codice_articolo = 'GIT-FIL-20'), 3, 10),
((SELECT id FROM prodotti WHERE codice_articolo = 'KENT-BLU-20'), 3, 12),
((SELECT id FROM prodotti WHERE codice_articolo = 'ELX-BLU-20'), 3, 10),
((SELECT id FROM prodotti WHERE codice_articolo = 'DUC-RED-20'), 3, 8),
((SELECT id FROM prodotti WHERE codice_articolo = 'FUT-BIA-20'), 3, 5),
((SELECT id FROM prodotti WHERE codice_articolo = 'ESSE-BLU-20'), 3, 10);