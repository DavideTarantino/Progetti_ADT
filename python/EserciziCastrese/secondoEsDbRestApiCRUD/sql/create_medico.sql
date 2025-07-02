drop type if exists ospedale.ruolo_medico_enum;
create type ospedale.ruolo_medico_enum as ENUM ('MEDICO', 'PRIMARIO', 'SPECIALIZZANDO');
create table if not exists ospedale.medico (
    id SERIAL Primary key,
    nome varchar(255),
    cognome varchar(255),
    matricola varchar(4) unique,
    ruolo ospedale.ruolo_medico_enum,
    id_specializzazione int references ospedale.specializzazione(id)
);

