SELECT protocolo, SUM(minutos) AS total
FROM apontamentos
GROUP BY protocolo
HAVING SUM(minutos) >= 60
ORDER BY total DESC, protocolo ASC;
