export async function criarChamado(titulo, setChamados, setMensagem) {
  try {
    const resposta = await fetch("/chamados", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ titulo })
    });
    if (resposta.status === 201) {
      const criado = await resposta.json();
      setChamados(anteriores => [...anteriores, criado]);
      setMensagem("Salvo");
    } else if (resposta.status === 422) {
      const dados = await resposta.json();
      setMensagem(dados.erro);
    } else {
      setMensagem("Não foi possível salvar.");
    }
  } catch {
    setMensagem("Falha na comunicação com a API.");
  }
}
