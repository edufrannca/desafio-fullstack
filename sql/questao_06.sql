SELECT e.id, COUNT(c.id) AS total
FROM equipes e
LEFT JOIN chamados c
    ON c.equipe_id = e.id AND c.status = 'aberto'
GROUP BY e.id;
