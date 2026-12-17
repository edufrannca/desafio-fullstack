# Desafio de desenvolvimento Full Stack – Estágio

**Linguagem escolhida:** Python.

Resolução das 20 questões de programação, PostgreSQL, React, integração e testes.

## Como executar

Pré-requisito: Python 3.10 ou superior. Na raiz do repositório:

```bash
python3 programacao/testes.py
```

O comando verifica as oito funções de programação com os exemplos do enunciado. As consultas SQL são trechos independentes para as tabelas fornecidas. Os componentes React e funções de integração são exemplos isolados, para uso em um projeto que forneça React e a API. Não há aplicação web nem servidor implementados, pois o desafio pede trechos e testes descritos, e não fornece uma API executável.

## Respostas

### 1. Fila de prioridades

Arquivo: [programacao/questoes.py](programacao/questoes.py)

```python
def ordenar_protocolos(chamados):
    vistos = set()
    altas = []
    demais = []
    for protocolo, prioridade in chamados:
        if protocolo in vistos:
            continue
        vistos.add(protocolo)
        if prioridade == "alta":
            altas.append(protocolo)
        else:
            demais.append(protocolo)
    return altas + demais
```

**Saída:** `[2, 9, 7, 5]`.

### 2. Tempo em atendimento

Arquivo: [programacao/questoes.py](programacao/questoes.py)

```python
from decimal import Decimal

def tempo_atendimento(eventos, minuto_atual):
    total = Decimal("0")
    inicio = None
    for tipo, minuto in eventos:
        minuto = Decimal(str(minuto))
        if tipo == "início":
            inicio = minuto
        else:
            total += minuto - inicio
            inicio = None
    if inicio is not None:
        total += Decimal(str(minuto_atual)) - inicio
    return total
```

**Saída:** 16,7 minutos: (12 − 5) + (29,7 − 20). Lista vazia: 0.

### 3. Encaminhamento de chamados

Arquivo: [programacao/questoes.py](programacao/questoes.py)

```python
def encaminhar(bloqueado, critico, horas):
    if bloqueado:
        return "triagem"
    if critico or horas >= 48:
        return "plantão"
    return "fila"
```

| Bloqueado | Crítico | Horas | Resultado |
|---|---|---:|---|
| sim | sim | 60 | triagem |
| não | não | 48 | plantão |
| não | não | 47 | fila |

O primeiro caso detecta a ordem errada: se a urgência fosse verificada antes do bloqueio, o retorno seria `plantão`.

### 4. Lote de importação

Arquivo: [programacao/questoes.py](programacao/questoes.py)

```python
def importar_lote(linhas):
    validos = []
    rejeitadas = []
    for numero, linha in enumerate(linhas, start=1):
        partes = linha.split(";")
        if len(partes) != 2:
            rejeitadas.append(numero)
            continue
        protocolo, titulo = partes
        if (not protocolo or not all("0" <= c <= "9" for c in protocolo)
                or len(titulo.strip()) < 3):
            rejeitadas.append(numero)
            continue
        valor = 0
        for digito in protocolo:
            valor = valor * 10 + int(digito)
        if valor <= 0:
            rejeitadas.append(numero)
            continue
        validos.append(valor)
    return validos, rejeitadas
```

**Saída:** protocolos válidos `[12, 18]`; linhas rejeitadas `[2, 3, 5]`. Considerei o formato com exatamente dois campos separados por ponto e vírgula.

### 5. Três chamados para revisão

Arquivo: [sql/questao_05.sql](sql/questao_05.sql)

```sql
SELECT id, abertura
FROM chamados
WHERE status = 'aberto' AND prioridade = 'alta'
ORDER BY abertura ASC, id ASC
LIMIT 3;
```

**Saída:** IDs `[3, 8, 5]`, com aberturas 01/06, 01/06 e 03/06.

### 6. Equipes com fila vazia

Arquivo: [sql/questao_06.sql](sql/questao_06.sql)

```sql
SELECT e.id, COUNT(c.id) AS total
FROM equipes e
LEFT JOIN chamados c
    ON c.equipe_id = e.id AND c.status = 'aberto'
GROUP BY e.id;
```

O `WHERE` elimina os chamados fechados e as linhas com `NULL` produzidas pelo `LEFT JOIN`. Colocando o filtro no `ON`, todas as equipes permanecem. `COUNT(c.id)` conta apenas os chamados correspondentes, retornando zero para as duas equipes sem chamados abertos.

### 7. Filtro combinado em React

Arquivo: [react/questao_07.jsx](react/questao_07.jsx)

```jsx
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
```

**IDs exibidos:** `[1, 3]`. O termo normalizado é `re`, presente em Rede e Impressora. O ID 2 é excluído por estar fechado.

### 8. Atualização de um único chamado

Arquivo: [react/questao_08.jsx](react/questao_08.jsx)

```jsx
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
```

O código original altera o objeto e reutiliza a mesma referência do array, o que pode fazer o React ignorar a atualização. `map` cria um novo array e o spread cria um novo objeto somente para o chamado selecionado.

### 9. Criação via API

Arquivo: [integracao/questao_09.mjs](integracao/questao_09.mjs)

```javascript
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
```

A requisição usa `title`, mas a API exige `titulo`. O `fetch` não rejeita automaticamente respostas HTTP 422; por isso é necessário verificar o status. Em 201, atualizo a lista e confirmo o salvamento; em 422, exibo a mensagem `erro` retornada pelo servidor.

### 10. Casos de teste para reabertura

| Status | Dias | Resultado esperado | Defeito detectado |
|---|---:|---|---|
| fechado | 7 | Permitir | Aceitar apenas dias menores que 7 |
| aberto | 3 | Negar | Ignorar o status |
| fechado | 8 | Negar | Ignorar o prazo |

### 11. Resumo por responsável

Arquivo: [programacao/questoes.py](programacao/questoes.py)

```python
def maior_responsavel(lancamentos):
    totais = {}
    for nome, minutos in lancamentos:
        if minutos <= 0:
            continue
        nome = nome.strip().lower()
        totais[nome] = totais.get(nome, 0) + minutos
    if not totais:
        return None
    return min(totais, key=lambda nome: (-totais[nome], nome))
```

**Saída:** `ana`. Bia e Ana totalizam 15 minutos cada; `ana` vem antes de `bia` em ordem alfabética. Sem lançamentos válidos, retorno ausência de resultado.

### 12. Duração média

Arquivo: [programacao/questoes.py](programacao/questoes.py)

```python
def duracao_media(duracoes):
    concluidos = [d for d in duracoes if d is not None]
    if not concluidos:
        return None
    return sum(concluidos) / len(concluidos)
```

O erro está no denominador: uma duração ausente não representa um chamado concluído. A média correta é (10 + 5) / 2 = **7,5 minutos**. Duração zero é válida; sem chamados concluídos, retorno ausência de resultado.

### 13. Reconciliação de protocolos

Arquivo: [programacao/questoes.py](programacao/questoes.py)

```python
def reconciliar(servidor, aplicativo):
    ids_servidor = set(servidor)
    ids_aplicativo = set(aplicativo)
    so_servidor = sorted(ids_servidor - ids_aplicativo)
    so_aplicativo = sorted(ids_aplicativo - ids_servidor)
    return so_servidor, so_aplicativo
```

**Saída:** somente servidor `[8, 10]`; somente aplicativo `[7]`.

### 14. Estado atual por protocolo

Arquivo: [programacao/questoes.py](programacao/questoes.py)

```python
def estado_atual(eventos):
    ultimos = {}
    for protocolo, minuto, status in eventos:
        if protocolo not in ultimos or minuto >= ultimos[protocolo][0]:
            ultimos[protocolo] = (minuto, status)
    return {protocolo: evento[1]
            for protocolo, evento in ultimos.items()}
```

**Saída:** protocolo 3 = `fechado`; protocolo 5 = `fechado`.

### 15. Filtro após a soma

Arquivo: [sql/questao_15.sql](sql/questao_15.sql)

```sql
SELECT protocolo, SUM(minutos) AS total
FROM apontamentos
GROUP BY protocolo
HAVING SUM(minutos) >= 60
ORDER BY total DESC, protocolo ASC;
```

| protocolo | total |
|---:|---:|
| 8 | 80 |
| 7 | 60 |

Filtrar `minutos >= 60` antes de somar eliminaria todas as linhas do protocolo 7 e a linha de 20 minutos do protocolo 8. O resultado incorreto seria somente (8, 60). `HAVING` aplica a condição após o agrupamento.

### 16. Chamados sem comentário

Arquivo: [sql/questao_16.sql](sql/questao_16.sql)

```sql
SELECT c.id
FROM chamados c
WHERE c.status = 'aberto'
  AND NOT EXISTS (
      SELECT 1 FROM comentarios co WHERE co.chamado_id = c.id
  );
```

**Saída:** `[5]`. A presença de `NULL` no `NOT IN` faz a comparação para o ID 5 resultar em valor desconhecido, rejeitado pelo `WHERE`. `NOT EXISTS` verifica se há comentário com o ID correspondente, sem esse problema.

### 17. Formulário que apaga o título

Arquivo: [react/questao_17.jsx](react/questao_17.jsx)

```jsx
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
```

O `await` espera a confirmação antes de limpar o campo. Se houver falha, o título é preservado e a mensagem é exibida. `disabled={enviando}` impede outro envio pelo botão enquanto a Promise estiver pendente.

### 18. Seleção após reordenar

Arquivo: [react/questao_18.jsx](react/questao_18.jsx)

```jsx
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
```

Antes da ordenação: ID 30. Depois, no código original: ID 10. Com a correção: ID 30. O estado guarda o ID e não o índice. Se o item sair da lista, `detalhe` será `null`; o ID fica guardado e pode voltar a ser localizado se o item retornar.

### 19. Filtro que falha entre tela e API

Arquivo: [integracao/questao_19.mjs](integracao/questao_19.mjs)

```javascript
export async function buscarChamados(somenteAbertos) {
  const parametros = new URLSearchParams();
  if (somenteAbertos) parametros.set("status", "aberto");
  const consulta = parametros.toString();
  const resposta = await fetch("/chamados" + (consulta ? `?${consulta}` : ""));
  if (!resposta.ok) throw new Error("Erro ao consultar chamados.");
  return resposta.json();
}
```

A falha está na montagem da requisição pela tela: `situacao` não é reconhecido pela API. A correção mínima é usar `status`: `GET /chamados?status=aberto`.

**Teste de integração:** preparar um chamado aberto (ID 1) e um fechado (ID 2) em um ambiente isolado; renderizar a tela usando a função real de busca; marcar “somente abertos”; capturar a requisição HTTP e conferir GET, caminho `/chamados`, parâmetro `status=aberto` e ausência de `situacao`. Conferir HTTP 200 e que apenas o ID 1 esteja no retorno e na tela. Não simular a função que monta a URL.

### 20. Edição rejeitada pelo servidor

**Teste de integração (API real em ambiente de teste):**

```text
Preparar chamado 21 com título "Rede" no banco de teste.
PATCH /chamados/21 com JSON {"titulo":" ab "}
Verificar status HTTP 422.
GET /chamados/21
Verificar status HTTP 200 e título "Rede".
```

**Controle positivo (dados preparados novamente):**

```text
Preparar chamado 21 com título "Rede".
PATCH /chamados/21 com JSON {"titulo":"VPN"}
Verificar status HTTP 200 e título "VPN" na resposta.
GET /chamados/21
Verificar status HTTP 200 e título "VPN".
```

O primeiro teste verifica que uma edição inválida não altera o registro; o segundo comprova que uma edição válida é persistida. A preparação é uma fixture do banco de teste, não um endpoint informado no enunciado.
