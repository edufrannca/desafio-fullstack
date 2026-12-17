from collections.abc import Sequence
from decimal import Decimal



# Questão 1 - Fila de prioridades
def ordenar_protocolos(chamados: list[tuple[int, str]]) -> list[int]:
    vistos: set[int] = set()
    altas: list[int] = []
    demais: list[int] = []
    for protocolo, prioridade in chamados:
        if protocolo in vistos:
            continue
        vistos.add(protocolo)
        if prioridade == "alta":
            altas.append(protocolo)
        else:
            demais.append(protocolo)
    return altas + demais


# Questão 2 - Tempo em atendimento
def tempo_atendimento(
    eventos: Sequence[tuple[str, int | float | Decimal]],
    minuto_atual: int | float | Decimal,
) -> Decimal:
    total = Decimal("0")
    inicio: Decimal | None = None
    for tipo, minuto in eventos:
        minuto_decimal = Decimal(str(minuto))
        if tipo == "início":
            inicio = minuto_decimal
        else:
            if inicio is None:
                raise ValueError("Pausa sem início de atendimento")
            total += minuto_decimal - inicio
            inicio = None
    if inicio is not None:
        total += Decimal(str(minuto_atual)) - inicio
    return total


# Questão 3 - Encaminhamento de chamados
def encaminhar(bloqueado: bool, critico: bool, horas: float) -> str:
    if bloqueado:
        return "triagem"
    if critico or horas >= 48:
        return "plantão"
    return "fila"


# Questão 4 - Lote de importação
def importar_lote(linhas: list[str]) -> tuple[list[int], list[int]]:
    validos: list[int] = []
    rejeitadas: list[int] = []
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


# Questão 11 - Resumo por responsável
def maior_responsavel(lancamentos: Sequence[tuple[str, float]]) -> str | None:
    totais: dict[str, float] = {}
    for nome, minutos in lancamentos:
        if minutos <= 0:
            continue
        nome = nome.strip().lower()
        totais[nome] = totais.get(nome, 0) + minutos
    if not totais:
        return None
    return min(totais, key=lambda nome: (-totais[nome], nome))


# Questão 12 - Duração média
def duracao_media(duracoes: Sequence[float | None]) -> float | None:
    concluidos = [d for d in duracoes if d is not None]
    if not concluidos:
        return None
    return sum(concluidos) / len(concluidos)


# Questão 13 - Reconciliação de protocolos
def reconciliar(
    servidor: list[int], aplicativo: list[int]
) -> tuple[list[int], list[int]]:
    ids_servidor = set(servidor)
    ids_aplicativo = set(aplicativo)
    so_servidor = sorted(ids_servidor - ids_aplicativo)
    so_aplicativo = sorted(ids_aplicativo - ids_servidor)
    return so_servidor, so_aplicativo


# Questão 14 - Estado atual por protocolo
def estado_atual(eventos: Sequence[tuple[int, float, str]]) -> dict[int, str]:
    ultimos: dict[int, tuple[float, str]] = {}
    for protocolo, minuto, status in eventos:
        if protocolo not in ultimos or minuto >= ultimos[protocolo][0]:
            ultimos[protocolo] = (minuto, status)
    return {protocolo: evento[1]
            for protocolo, evento in ultimos.items()}
