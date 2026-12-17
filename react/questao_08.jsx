import { useState } from "react";

export default function ListaConclusao({ iniciais }) {
  const [chamados, setChamados] = useState(iniciais);

  function concluir(id) {
    setChamados(anteriores => anteriores.map(chamado =>
      chamado.id === id ? { ...chamado, status: "fechado" } : chamado
    ));
  }

  return (
    <ul>
      {chamados.map(chamado => (
        <li key={chamado.id}>
          {chamado.titulo} - {chamado.status}{" "}
          <button onClick={() => concluir(chamado.id)}>Concluir</button>
        </li>
      ))}
    </ul>
  );
}
