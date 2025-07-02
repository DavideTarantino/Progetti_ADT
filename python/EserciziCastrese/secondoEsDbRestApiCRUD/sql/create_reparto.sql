create table ospedale.reparto (
    id serial primary key,
    nome varchar(255),
    posti_letto int,
    numero_medici int,
    numero_altro_personale int,
    id_specializzazione_reparto int references ospedale.specializzazione(id) 
);