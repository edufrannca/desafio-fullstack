import { useState } from "react";

export default function FormularioChamado({ salvar }) {
  const [titulo, setTitulo] = useState("");
  const [enviando, setEnviando] = useState(false);
  const [erro, setErro] = useState("");

  async function enviar() {
    if (enviando) return;
    setEnviando(true);
    setErro("");
    try {
      await salvar(titulo);
      setTitulo("");
    } catch (falha) {
      setErro(falha?.message || String(falha || "Erro ao salvar."));
    } finally {
      setEnviando(false);
    }
  }

  return (
    <div>
      <label>Título <input value={titulo} disabled={enviando}
        onChange={evento => setTitulo(evento.target.value)} /></label>
      <button type="button" onClick={enviar} disabled={enviando}>
        {enviando ? "Salvando..." : "Salvar"}
      </button>
      {erro && <p role="alert">{erro}</p>}
    </div>
  );
}
