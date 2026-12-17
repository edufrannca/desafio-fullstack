import { useState } from "react";

export default function SelecaoChamados({ chamados }) {
  const [idSelecionado, setIdSelecionado] = useState(null);
  const detalhe = chamados.find(c => c.id === idSelecionado) ?? null;

  return (
    <div>
      {chamados.map(chamado => (
        <button key={chamado.id}
                onClick={() => setIdSelecionado(chamado.id)}>
          Chamado {chamado.id}
        </button>
      ))}
      {detalhe ? <p>Chamado {detalhe.id}</p> : <p>Sem seleção disponível.</p>}
    </div>
  );
}
