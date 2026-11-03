import duckdb

# Ouvre (ou crée) le fichier de base de données
con = duckdb.connect("pompes.duckdb")

# Crée le tableau "pompes" avec ses colonnes
con.execute("""
CREATE OR REPLACE TABLE pompes (
    repere          VARCHAR,   -- identifiant de la pompe
    client          VARCHAR,
    type_pompe      VARCHAR,
    fluide          VARCHAR,
    debit_m3h       DOUBLE,    -- débit en m3/h
    hauteur_m       DOUBLE,    -- hauteur manométrique en mètres
    puissance_kw    DOUBLE,    -- puissance moteur en kW
    materiau_corps  VARCHAR
)
""")

# Ajoute 6 pompes de test
con.execute("""
INSERT INTO pompes VALUES
    ('P-101',  'Client A', 'centrifuge', 'eau',            24,  45,  7.5, 'Inox 316L'),
    ('P-102',  'Client A', 'centrifuge', 'eau',            30,  38,  5.5, 'Fonte'),
    ('P-201',  'Client B', 'centrifuge', 'acide sulfurique', 12, 60, 11.0, 'CF8M'),
    ('P-202',  'Client B', 'volumétrique', 'boue',          8,  25,  4.0, 'Fonte'),
    ('P-301',  'Client C', 'centrifuge', 'eau de mer',     50,  32, 15.0, 'Duplex'),
    ('P-302',  'Client C', 'immergée',   'eaux usées',     40,  20,  9.0, 'Inox 304')
""")

# Vérification
print(con.execute("SELECT COUNT(*) FROM pompes").fetchone()[0], "pompes créées")
con.close()