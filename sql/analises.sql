-- Equivalentes às consultas usadas em src/analyze.py.
-- Esquema: campaigns(contact TEXT, attempts INTEGER, subscribed INTEGER).
SELECT COUNT(*) AS registros, SUM(subscribed) AS adesoes,
       ROUND(100.0 * AVG(subscribed), 2) AS taxa_adesao_pct
FROM campaigns;

SELECT contact, COUNT(*) AS registros, SUM(subscribed) AS adesoes,
       ROUND(100.0 * AVG(subscribed), 2) AS taxa_adesao_pct
FROM campaigns GROUP BY contact ORDER BY contact;

SELECT CASE WHEN attempts = 1 THEN '1' WHEN attempts = 2 THEN '2'
            WHEN attempts = 3 THEN '3' WHEN attempts <= 5 THEN '4-5'
            ELSE '6+' END AS faixa_contatos,
       COUNT(*) AS registros, SUM(subscribed) AS adesoes,
       ROUND(100.0 * AVG(subscribed), 2) AS taxa_adesao_pct
FROM campaigns GROUP BY faixa_contatos;
