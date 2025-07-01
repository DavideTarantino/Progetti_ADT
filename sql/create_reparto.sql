create table if not EXISTS ospedale.reparto(
    id SERIAL PRIMARY KEY,
    nome varchar(255) not null,
    posti_letto int not null,
    numero_medici int not null,
    numero_altro_personale int not null,
    id_specializzazione_reparto int not null,
    foreign KEY (id_specializzazione_reparto) references ospedale.specializzazione(id)
);