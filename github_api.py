"""Consultas à API pública do GitHub: issues fáceis e seus PRs abertos."""

import json
import urllib.parse
import urllib.request

from telegram_bot import ler_env

API = "https://api.github.com"


def _pedir(caminho):
    """Faz um GET na API do GitHub e devolve o JSON. Usa token do .env se existir."""
    env = ler_env()
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "cafe-do-dev",
    }
    token = env.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(f"{API}{caminho}", headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resposta:  # nosec B310
        return json.load(resposta)


# Frases com que as pessoas "chamam" uma issue nos comentários
FRASES_CLAIM = (
    "i'd like to",
    "i would like to",
    "i'll take",
    "i will take",
    "i'll work",
    "i will work",
    "working on this",
    "work on this",
    "can i work",
    "can i take",
    "can i pick",
    "picking this up",
    "pick this up",
    "assign me",
    "assign this to me",
    "assign it to me",
    "i'm on it",
    "i am on it",
    "take this one",
    "i'm interested",
    "i am interested",
    "started working",
    "i'll give it a",
)


def _issue_ocupada(repo, numero):
    """True se a issue já tem PR vinculado ou alguém a chamou nos comentários.

    Lê a timeline da issue (comentários + referências cruzadas), bem mais
    confiável que buscar o número no corpo dos PRs.
    """
    try:
        eventos = _pedir(f"/repos/{repo}/issues/{numero}/timeline?per_page=100")
    except Exception:
        return False  # na dúvida (erro de rede/limite), não esconde a issue
    for ev in eventos:
        tipo = ev.get("event")
        if tipo == "cross-referenced":
            fonte = ev.get("source", {}).get("issue", {})
            pr = fonte.get("pull_request")
            if pr and fonte.get("state") == "open":
                return True  # já existe PR aberto ligado à issue
        elif tipo == "commented":
            corpo = (ev.get("body") or "").lower()
            if any(frase in corpo for frase in FRASES_CLAIM):
                return True  # alguém já chamou a issue
    return False


def _item_issue(repo, item):
    return {
        "repo": repo,
        "numero": item["number"],
        "titulo": item["title"],
        "url": item["html_url"],
    }


_estrelas_cache = {}


def _estrelas(repo):
    """Nº de estrelas do repositório (com cache para não repetir chamadas)."""
    if repo not in _estrelas_cache:
        try:
            _estrelas_cache[repo] = _pedir(f"/repos/{repo}").get("stargazers_count", 0)
        except Exception:
            _estrelas_cache[repo] = 0
    return _estrelas_cache[repo]


def _buscar_globais(quantas, ja_vistos, min_estrelas=300, linguagem="python"):
    """Busca global por 'good first issue' de Python em projetos populares e livres.

    A busca de issues não filtra por estrelas, então checamos repo a repo.
    """
    achadas = []
    consulta = urllib.parse.urlencode(
        {
            "q": (
                f'label:"good first issue" language:{linguagem} '
                "state:open no:assignee"
            ),
            "sort": "updated",
            "order": "desc",
            "per_page": 50,
        }
    )
    try:
        dados = _pedir(f"/search/issues?{consulta}")
    except Exception:
        return achadas
    for item in dados.get("items", []):
        if len(achadas) >= quantas:
            break
        if "pull_request" in item or item["html_url"] in ja_vistos:
            continue
        repo = item["repository_url"].split("/repos/")[-1]
        if _estrelas(repo) < min_estrelas:
            continue
        if _issue_ocupada(repo, item["number"]):
            continue
        achadas.append(_item_issue(repo, item))
    return achadas


def buscar_issues(repos, labels, quantas):
    """Devolve até `quantas` issues abertas, sem dono e sem PR aberto citando elas.

    Primeiro tenta nos repositórios fixos; se faltarem, completa com uma busca
    global no GitHub por 'good first issue' de Python recém-abertas.
    """
    achadas = []
    rotulos = ",".join(labels)
    for repo in repos:
        if len(achadas) >= quantas:
            break
        try:
            consulta = urllib.parse.urlencode(
                {"labels": rotulos, "state": "open", "per_page": 10}
            )
            itens = _pedir(f"/repos/{repo}/issues?{consulta}")
        except Exception:
            continue  # um repo que falhar não derruba o resto
        for item in itens:
            if len(achadas) >= quantas:
                break
            # o endpoint de issues também traz PRs; pula os PRs
            if "pull_request" in item:
                continue
            # só as livres: sem ninguém designado...
            if item.get("assignee"):
                continue
            # ...e sem PR aberto já atacando ela
            if _issue_ocupada(repo, item["number"]):
                continue
            achadas.append(_item_issue(repo, item))

    if len(achadas) < quantas:
        vistos = {i["url"] for i in achadas}
        achadas += _buscar_globais(quantas - len(achadas), vistos)
    return achadas[:quantas]


def meus_prs_abertos(usuario):
    """Lista os pull requests abertos que você é autor."""
    consulta = urllib.parse.urlencode(
        {"q": f"author:{usuario} type:pr state:open", "per_page": 20}
    )
    try:
        dados = _pedir(f"/search/issues?{consulta}")
    except Exception:
        return []
    prs = []
    for item in dados.get("items", []):
        # o repo vem embutido na URL da API; extrai "owner/repo"
        partes = item["repository_url"].split("/repos/")[-1]
        prs.append(
            {
                "repo": partes,
                "numero": item["number"],
                "titulo": item["title"],
                "url": item["html_url"],
            }
        )
    return prs
