create table if not EXISTS ospedale.referente(
    id SERIAL PRIMARY KEY,
    mat_medico varchar(4),
    mat_referente varchar(4)
);