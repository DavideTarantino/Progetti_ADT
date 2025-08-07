create table if not exists ospedale.specializzazione(
    id SERIAL primary key,
    abbreviazione varchar(3) unique,
    nome_completo varchar(255) unique
);