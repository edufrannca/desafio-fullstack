export async function buscarChamados(somenteAbertos) {
  const parametros = new URLSearchParams();
  if (somenteAbertos) parametros.set("status", "aberto");
  const consulta = parametros.toString();
  const resposta = await fetch("/chamados" + (consulta ? `?${consulta}` : ""));
  if (!resposta.ok) throw new Error("Erro ao consultar chamados.");
  return resposta.json();
}
