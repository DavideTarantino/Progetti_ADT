create database gestionale_prenotazione_sale;
create table utenti(
	id serial primary key,
	nome varchar(255),
	cognome varchar(255),
	cf varchar(16) unique,
	email varchar(255),
	attivo boolean,
	created_at timestamp default CURRENT_TIMESTAMP,
	updated_at timestamp,
	deleted_at timestamp
);
create type days as enum ('LUN-VEN', 'WEEKEND', 'ALLWAYS');
create type hours as enum ('08:00 - 09:00', '08:00 - 10:00', '08:00 - 11:00', '08:00 - 12:00',
							'08:00 - 13:00', '08:00 - 14:00', '08:00 - 15:00', '08:00 - 16:00',
							'09:00 - 10:00', '09:00 - 11:00', '09:00 - 12:00', '09:00 - 13:00',
							'09:00 - 14:00', '09:00 - 15:00', '09:00 - 16:00',
							'10:00 - 11:00', '10:00 - 12:00', '10:00 - 13:00', '10:00 - 14:00',
							'10:00 - 15:00', '10:00 - 16:00',
							'11:00 - 12:00', '11:00 - 13:00', '11:00 - 14:00', '11:00 - 15:00',
							'11:00 - 16:00',
							'12:00 - 13:00', '12:00 - 14:00', '12:00 - 15:00', '12:00 - 16:00',
							'13:00 - 14:00', '13:00 - 15:00', '13:00 - 16:00',
							'14:00 - 15:00', '14:00 - 16:00',
							'15:00 - 16:00');
 
create table sale(
	cod_sala varchar(36) primary key,
	nome varchar(255) unique,
	capienza integer,
	manutenzione boolean,
	disponibilita_giorni days,
	disponibilita_ore hours
);
create table prenotazioni(
	cod_prenotazione varchar(36) primary key,
	cod_sala varchar(36),
	cf_utente varchar(16),
	giorno date,
	ora_inizio varchar(5),
	ora_fine varchar(5),
	partecipanti_previsti integer,
	created_at timestamp default CURRENT_TIMESTAMP,
	foreign key (cod_sala) references sale(cod_sala),
	foreign key (cf_utente) references utenti(cf)
);
create type cod_temp as enum ('REMINDER_INIZIO', 'REMINDER_FINE', 'SOLLECITO_CHECKOUT');
create table email(
	id_email serial primary key,
	codice_template cod_temp,
	descrizione varchar(255),
	messaggio text
);
create type ope as enum ('UTENTE_REGISTRATO', 'UTENTE_MODIFICATO', 'UTENTE_RIMOSSO',
						'PRENOTAZIONE_EFFETTUATA', 'PRENOTAZIONE_CANCELLATA',
						'CHECKOUT_EFFETTUATO', 'EMAIL_INVIATA');
create type who as enum ('SISTEMA', 'UTENTE', 'BATCH');
create table audit(
	id_audit serial primary key,
	operazione ope,
	who_created who,
	cod_prenotazione varchar(36),
	id_utente integer,
	created_at timestamp default CURRENT_TIMESTAMP,
	foreign key (id_utente) references utenti(id),
	foreign key (cod_prenotazione) references prenotazioni(cod_prenotazione)
);
--Drop e truncate table
drop table utenti cascade;
drop table sale cascade;
drop table prenotazioni cascade;
drop table email cascade;
drop table audit cascade;
drop type days cascade;
drop type hours cascade;
drop type cod_temp cascade;
drop type ope cascade;
drop type who cascade;
truncate table utenti restart identity;
truncate table sale restart identity;
truncate table prenotazioni restart identity;
truncate table email restart identity;
truncate table audit restart identity;

INSERT INTO sale (cod_sala, nome, capienza, manutenzione, disponibilita_giorni, disponibilita_ore) VALUES
(gen_random_uuid(), 'Ariete',    120, false, 'LUN-VEN', '09:00 - 12:00'),
(gen_random_uuid(), 'Toro',      150, false, 'ALLWAYS', '10:00 - 13:00'),
(gen_random_uuid(), 'Gemelli',   80,  true,  'LUN-VEN', '08:00 - 11:00'),
(gen_random_uuid(), 'Cancro',    200, false, 'WEEKEND', '14:00 - 16:00'),
(gen_random_uuid(), 'Leone',     95,  false, 'ALLWAYS', '09:00 - 15:00'),
(gen_random_uuid(), 'Vergine',   130, true,  'LUN-VEN', '08:00 - 12:00'),
(gen_random_uuid(), 'Bilancia',  160, false, 'ALLWAYS', '13:00 - 16:00'),
(gen_random_uuid(), 'Scorpione', 70,  false, 'WEEKEND', '11:00 - 14:00'),
(gen_random_uuid(), 'Sagittario',180, false, 'ALLWAYS', '08:00 - 14:00'),
(gen_random_uuid(), 'Capricorno',110, true,  'LUN-VEN', '10:00 - 16:00'),
(gen_random_uuid(), 'Acquario',  140, false, 'WEEKEND', '12:00 - 15:00'),
(gen_random_uuid(), 'Pesci',     90,  false, 'ALLWAYS', '09:00 - 13:00');