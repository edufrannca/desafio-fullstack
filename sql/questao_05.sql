SELECT id, abertura
FROM chamados
WHERE status = 'aberto' AND prioridade = 'alta'
ORDER BY abertura ASC, id ASC
LIMIT 3;
