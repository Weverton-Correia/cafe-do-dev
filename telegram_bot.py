"""Fala com o Telegram: lê o token/chat_id do .env (ou do ambiente) e envia."""

import json
import os
import urllib.parse
import urllib.request
from pathlib import Path

PASTA = Path(__file__).parent

CHAVES = ("TELEGRAM_TOKEN", "TELEGRAM_CHAT_ID", "GITHUB_TOKEN")


def ler_env():
    """Lê as configurações do .env e também das variáveis de ambiente.

    As variáveis de ambiente têm prioridade — é assim que o GitHub Actions
    passa os segredos, sem precisar de um arquivo .env no servidor.
    """
    env = {}
    arquivo = PASTA / ".env"
    if arquivo.exists():
        for linha in arquivo.read_text(encoding="utf-8").splitlines():
            linha = linha.strip()
            if linha and not linha.startswith("#") and "=" in linha:
                chave, valor = linha.split("=", 1)
                env[chave] = valor
    for chave in CHAVES:
        if os.environ.get(chave):
            env[chave] = os.environ[chave]
    return env


def enviar(texto):
    """Envia uma mensagem de texto para o seu chat do Telegram."""
    env = ler_env()
    url = f"https://api.telegram.org/bot{env['TELEGRAM_TOKEN']}/sendMessage"
    dados = urllib.parse.urlencode(
        {"chat_id": env["TELEGRAM_CHAT_ID"], "text": texto}
    ).encode("utf-8")
    with urllib.request.urlopen(url, data=dados, timeout=15) as resposta:  # nosec B310
        return json.load(resposta)


def obter_updates(offset=0):
    """Lê as mensagens novas enviadas ao bot (a partir de `offset`)."""
    env = ler_env()
    url = f"https://api.telegram.org/bot{env['TELEGRAM_TOKEN']}/getUpdates?offset={offset}"
    with urllib.request.urlopen(url, timeout=20) as resposta:  # nosec B310
        return json.load(resposta).get("result", [])


if __name__ == "__main__":
    r = enviar("☕ Café do Dev tá no ar! Em breve: vagas, issues e desafios toda manhã.")
    print("Enviado!" if r.get("ok") else r)
