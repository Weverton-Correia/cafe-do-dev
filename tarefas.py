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
    "Aplicar em 3 vagas",
    "Resolver 1 issue com o Claude",
    "Estudar 30 min de SIEM/KQL",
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


def obter_offset():
    return _carregar().get("telegram_offset", 0)


def salvar_offset(valor):
    dados = _carregar()
    dados["telegram_offset"] = valor
    _salvar(dados)
