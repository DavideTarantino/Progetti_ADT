create database magazzino;

CREATE TABLE prodotti (
    id SERIAL PRIMARY KEY,
    codice_articolo TEXT NOT NULL UNIQUE,
    nome TEXT NOT NULL,
    prezzo_cent INTEGER NOT NULL CHECK (prezzo_cent >= 0),
    attivo INTEGER NOT NULL DEFAULT 1 CHECK (attivo IN (0, 1)),
    creato_il TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE giacenze (
    prodotto_id INTEGER PRIMARY KEY,
    quantita INTEGER NOT NULL CHECK (quantita >= 0),
    FOREIGN KEY (prodotto_id) REFERENCES prodotti(id) ON DELETE CASCADE
);

CREATE TABLE avvisi (
    id SERIAL PRIMARY KEY,
    prodotto_id INTEGER NOT NULL,
    messaggio TEXT NOT NULL,
    ts TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (prodotto_id) REFERENCES prodotti(id) ON DELETE CASCADE
);