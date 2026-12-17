SELECT c.id
FROM chamados c
WHERE c.status = 'aberto'
  AND NOT EXISTS (
      SELECT 1 FROM comentarios co WHERE co.chamado_id = c.id
  );
