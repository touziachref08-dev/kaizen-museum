CREATE TABLE IF NOT EXISTS salles (
    code TEXT PRIMARY KEY,
    nom TEXT NOT NULL,
    description TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS inventions (
    code TEXT PRIMARY KEY,
    titre TEXT NOT NULL,
    annee INTEGER NOT NULL CHECK (annee BETWEEN 2006 AND 2046),
    salle TEXT NOT NULL REFERENCES salles(code),
    resume TEXT NOT NULL,
    impact TEXT NOT NULL,
    fiction INTEGER NOT NULL CHECK (fiction IN (0, 1))
);
