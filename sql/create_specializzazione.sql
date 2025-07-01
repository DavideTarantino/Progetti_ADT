create table if not EXISTS ospedale.specializzazione(
    id SERIAL PRIMARY KEY,
    abbreviazione varchar(3),
    nome_completo varchar(255)
);