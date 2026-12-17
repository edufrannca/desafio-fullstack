export default function ListaChamados({ chamados, busca, somenteAbertos }) {
  const termo = busca.trim().toLowerCase();
  const visiveis = chamados.filter(chamado =>
    chamado.titulo.toLowerCase().includes(termo) &&
    (!somenteAbertos || chamado.status === "aberto")
  );

  return (
    <ul>
      {visiveis.map(chamado => (
        <li key={chamado.id}>{chamado.titulo}</li>
      ))}
    </ul>
  );
}
