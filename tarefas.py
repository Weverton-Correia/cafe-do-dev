"""Estado local (JSON): itens com número e status, candidaturas e offset.

Um "item" pode ser uma vaga, uma issue ou um desafio. Todos têm um número
único (id) e um status (feito ou não). Você marca pelo número.
"""

import json
from datetime import date, timedelta
from pathlib import Path

import config

ARQUIVO = Path(__file__).parent / "dados_tarefas.json"

SEMENTE_DESAFIOS = [
    "Ajustar título e Sobre do LinkedIn pra dev Python + segurança",
    "Fixar os 5 repos no perfil do GitHub",
    "Passar na prova de saída do Mundo 1 (23/12)",
]


def _acrescentar(dados, tipo, texto, url):
    item = {
        "id": dados["proximo_id"],
        "tipo": tipo,
        "texto": texto,
        "url": url,
        "feito": False,
    }
    dados["itens"].append(item)
    dados["proximo_id"] += 1
    return item


def _novo():
    dados = {"itens": [], "proximo_id": 1, "candidaturas": [], "telegram_offset": 0}
    for texto, url in config.VAGAS_FIXAS:
        _acrescentar(dados, "vaga", texto, url)
    for texto in SEMENTE_DESAFIOS:
        _acrescentar(dados, "desafio", texto, None)
    return dados


def _carregar():
    if ARQUIVO.exists():
        return json.loads(ARQUIVO.read_text(encoding="utf-8"))
    dados = _novo()
    _salvar(dados)
    return dados


def _salvar(dados):
    ARQUIVO.write_text(
        json.dumps(dados, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def itens(tipo=None, incluir_feitos=True):
    lista = _carregar()["itens"]
    if tipo:
        lista = [i for i in lista if i["tipo"] == tipo]
    if not incluir_feitos:
        lista = [i for i in lista if not i["feito"]]
    return lista


def adicionar(tipo, texto, url=None):
    dados = _carregar()
    item = _acrescentar(dados, tipo, texto, url)
    _salvar(dados)
    return item["id"]


def marcar_feito(id_item):
    """Marca o item pelo número. Devolve o item marcado, ou None se não existir."""
    dados = _carregar()
    for i in dados["itens"]:
        if i["id"] == id_item:
            i["feito"] = True
            _salvar(dados)
            return i
    return None


def sincronizar_vagas(vagas):
    """Adiciona as vagas do config que ainda não estão na lista (compara pelo link)."""
    dados = _carregar()
    urls = {i["url"] for i in dados["itens"] if i["tipo"] == "vaga"}
    novas = 0
    for texto, url in vagas:
        if url not in urls:
            _acrescentar(dados, "vaga", texto, url)
            urls.add(url)
            novas += 1
    if novas:
        _salvar(dados)
    return novas


def sincronizar_issues(issues):
    """Adiciona issues novas (por URL), sem duplicar nem reabrir as já feitas."""
    dados = _carregar()
    urls = {i["url"] for i in dados["itens"] if i["tipo"] == "issue"}
    novas = 0
    for iss in issues:
        if iss["url"] not in urls:
            _acrescentar(dados, "issue", f"[{iss['repo']}] {iss['titulo']}", iss["url"])
            novas += 1
    if novas:
        _salvar(dados)
    return novas


def registrar_candidatura():
    dados = _carregar()
    dados["candidaturas"].append(date.today().isoformat())
    _salvar(dados)
    return candidaturas_na_semana()


def candidaturas_na_semana():
    """Conta as candidaturas desde a segunda-feira desta semana."""
    hoje = date.today()
    segunda = hoje - timedelta(days=hoje.weekday())
    return sum(
        1 for d in _carregar()["candidaturas"] if date.fromisoformat(d) >= segunda
    )


def registrar_estudo():
    """Marca hoje como dia de estudo (no máximo uma vez por dia)."""
    dados = _carregar()
    hoje = date.today().isoformat()
    dias = dados.setdefault("estudos", [])
    if hoje not in dias:
        dias.append(hoje)
        _salvar(dados)
    return estudos_na_semana()


def estudos_na_semana():
    """Conta os dias de estudo desde a segunda-feira desta semana."""
    hoje = date.today()
    segunda = hoje - timedelta(days=hoje.weekday())
    return sum(
        1 for d in _carregar().get("estudos", []) if date.fromisoformat(d) >= segunda
    )


def estudou_hoje():
    return date.today().isoformat() in _carregar().get("estudos", [])


def marcar_circuito(codigo):
    """Marca um desafio do Circuito Dev (ex.: 'd07') como feito. Devolve quantos já foram."""
    dados = _carregar()
    feitos = dados.setdefault("circuito", [])
    if codigo not in feitos:
        feitos.append(codigo)
        _salvar(dados)
    return len(feitos)


def circuito_feitos():
    return _carregar().get("circuito", [])


def resumo_enviado_em():
    """Data (AAAA-MM-DD, de Brasília) do último resumo da manhã enviado."""
    return _carregar().get("resumo_enviado_em")


def marcar_resumo_enviado(dia):
    dados = _carregar()
    dados["resumo_enviado_em"] = dia
    _salvar(dados)


def obter_offset():
    return _carregar().get("telegram_offset", 0)


def salvar_offset(valor):
    dados = _carregar()
    dados["telegram_offset"] = valor
    _salvar(dados)
