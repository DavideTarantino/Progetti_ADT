create table ospedale.referente (
    id serial primary key,
    mat_medico varchar(4),
    mat_referente varchar(4) unique
)