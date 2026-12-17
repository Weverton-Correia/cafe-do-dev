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


def buscar_issues(repos, labels, quantas):
    """Devolve até `quantas` issues abertas, sem dono, com um dos rótulos dados."""
    achadas = []
    rotulos = ",".join(labels)
    for repo in repos:
        try:
            consulta = urllib.parse.urlencode(
                {"labels": rotulos, "state": "open", "per_page": 10}
            )
            itens = _pedir(f"/repos/{repo}/issues?{consulta}")
        except Exception:
            continue  # um repo que falhar não derruba o resto
        for item in itens:
            # o endpoint de issues também traz PRs; pula os PRs
            if "pull_request" in item:
                continue
            # só as livres (sem ninguém designado)
            if item.get("assignee"):
                continue
            achadas.append(
                {
                    "repo": repo,
                    "numero": item["number"],
                    "titulo": item["title"],
                    "url": item["html_url"],
                }
            )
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
