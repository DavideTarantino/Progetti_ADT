DROP TYPE IF EXISTS ospedale.ruolo_medico_enum;
create type ospedale.ruolo_medico_enum as ENUM ('MEDICO','PRIMARIO','SPECIALIZZANDO');

create table IF NOT EXISTS ospedale.medico(
    id SERIAL PRIMARY KEY,
    nome varchar(255) NOT NULL,
    cognome varchar(255) NOT NULL,
    matricola varchar(4) NOT NULL,
    ruolo ospedale.ruolo_medico_enum NOT NULL,
    id_specializzazione int not null
);


