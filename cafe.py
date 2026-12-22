"""Café do Dev — assistente pessoal pelo Telegram.

Comandos no terminal:
    python cafe.py manha        # monta e envia o resumo da manhã
    python cafe.py manha-auto   # idem, mas só uma vez por dia e a partir das 7h
    python cafe.py ler          # processa o que você respondeu ao bot
    python cafe.py lista        # mostra todos os itens no terminal
    python cafe.py teste        # envia uma mensagem de teste

Respondendo ao bot no Telegram:
    apliquei <nº>   marca a vaga como aplicada (✅) e conta no placar
    estudei         marca hoje como dia de estudo (conta no placar)
    estudo          mostra o estudo de hoje
    fiz d07         marca o desafio do Circuito Dev como feito
    circuito        mostra o progresso e os próximos desafios do Circuito Dev
    feito <nº>      marca a issue ou o desafio como feito (✅)
    add <texto>     cria um desafio novo
    vaga <descrição> <link>   adiciona uma vaga pra acompanhar
    lista           mostra tudo com os números
    vagas           mostra só as vagas
    resumo          manda o resumo completo
"""

import sys
from datetime import datetime, timedelta, timezone

import config
import tarefas
from github_api import buscar_issues, meus_prs_abertos
from telegram_bot import enviar, obter_updates

AJUDA = (
    "Comandos: apliquei <nº> | estudei | estudo | fiz d07 | circuito | feito <nº> | "
    "add <texto> | vaga <descrição> <link> | lista | vagas | resumo"
)


def _linha(item):
    marca = "✅" if item["feito"] else f"({item['id']})"
    texto = f"{marca} {item['texto']}"
    if item.get("url"):
        texto += f"\n   {item['url']}"
    return texto


def _secao_vagas():
    tarefas.sincronizar_vagas(config.VAGAS_FIXAS)
    linhas = ["💼 VAGAS — responda: apliquei <nº>", ""]
    vagas = tarefas.itens(tipo="vaga")
    vazio = ["(nenhuma acompanhada agora: procure nos links abaixo)"]
    linhas += [_linha(i) for i in vagas] or vazio
    linhas += ["", "🔎 Procurar mais (DevOps/Cloud → SRE → Infra com cloud):"]
    linhas += [f"• {link}" for link in config.LINKS_BUSCA]
    linhas += ["", "Achou uma boa? Manda: vaga <descrição> <link>"]
    return "\n".join(linhas)


def _adicionar_vaga(resto):
    """'vaga Dev Python Jr na X https://...' → separa a descrição do link."""
    partes = resto.split()
    link = next((p for p in partes if p.startswith(("http://", "https://"))), None)
    if not link:
        return "Faltou o link. Use: vaga <descrição> <link>"
    descricao = " ".join(p for p in partes if p != link).strip() or "Vaga sem descrição"
    numero = tarefas.adicionar("vaga", descricao, link)
    return f"✅ Vaga {numero} adicionada: {descricao}\nQuando aplicar: apliquei {numero}"


def _secao_issues():
    tarefas.sincronizar_issues(
        buscar_issues(config.REPOS_ISSUES, config.LABELS_FACEIS, config.QUANTAS_ISSUES)
    )
    issues = tarefas.itens(tipo="issue", incluir_feitos=False)
    if not issues:
        return (
            "🛠️ ISSUES\n\n"
            "Nenhuma issue fácil livre agora (as boas são pegas em minutos).\n"
            "Caça rápida — pegue uma ao vivo e comente que vai fazer:\n"
            "• Python, mais novas: "
            "https://github.com/search?q=label%3A%22good+first+issue%22"
            "+language%3Apython+state%3Aopen+no%3Aassignee&type=issues&s=created&o=desc\n"
            "• help wanted: https://github.com/search?q=label%3A%22help+wanted%22"
            "+language%3Apython+state%3Aopen+no%3Aassignee&type=issues&s=created&o=desc\n"
            "Ou melhor: ache um bug/teste faltando num repo que você usa e "
            "a gente abre o PR (sem disputa)."
        )
    linhas = ["🛠️ ISSUES — responda: feito <nº> (a gente resolve junto)", ""]
    linhas += [_linha(i) for i in issues]
    return "\n".join(linhas)


def _secao_desafios():
    linhas = ["🎯 DESAFIOS — responda: feito <nº>", ""]
    linhas += [_linha(i) for i in tarefas.itens(tipo="desafio")]
    return "\n".join(linhas)


def _secao_prs():
    prs = meus_prs_abertos(config.GITHUB_USER)
    if not prs:
        return "📬 SEUS PRs\n\nNenhum PR aberto no momento."
    linhas = ["📬 SEUS PRs ABERTOS", ""]
    linhas += [f"• [{p['repo']}#{p['numero']}] {p['titulo']}" for p in prs]
    return "\n".join(linhas)


def _normalizar_desafio(texto):
    """'d7', 'D07' ou '7' viram 'd07'. Devolve None se não for um desafio que existe."""
    numero = texto.lower().removeprefix("d")
    if not numero.isdigit():
        return None
    codigo = f"d{int(numero):02}"
    return codigo if codigo in dict(config.CIRCUITO) else None


def _proximos_desafios(quantos):
    feitos = tarefas.circuito_feitos()
    return [(c, t) for c, t in config.CIRCUITO if c not in feitos][:quantos]


def _barra(feitos, total, tamanho=10):
    """Barra de progresso: 🟩 bloco completo, 🟨 bloco em andamento, ⬜ falta.

    Com 50 desafios e 10 quadrados, cada quadrado vale 5 desafios.
    Ex.: 7 de 50 → 🟩🟨⬜⬜⬜⬜⬜⬜⬜⬜ 7/50 (14%)
    """
    cheios = feitos * tamanho // total
    barra = "🟩" * cheios
    if feitos * tamanho % total and cheios < tamanho:
        barra += "🟨"
    barra += "⬜" * (tamanho - len(barra))  # cada quadrado é 1 caractere
    return f"{barra} {feitos}/{total} ({feitos * 100 // total}%)"


def _secao_circuito():
    feitos = len(tarefas.circuito_feitos())
    total = len(config.CIRCUITO)
    proximos = _proximos_desafios(1)
    if not proximos:
        return (
            f"🏁 CIRCUITO DEV\n{_barra(feitos, total)}\n🏆 Terminou os 50! "
            "Bora pra caça ao bug (estação 3)."
        )
    codigo, titulo = proximos[0]
    return (
        f"🏁 CIRCUITO DEV\n{_barra(feitos, total)}\n\n"
        f"Próximo: {codigo} · {titulo}\n"
        f"Testar: py testar.py {codigo} · Passou? Responda: fiz {codigo}"
    )


def _comando_circuito():
    proximos = _proximos_desafios(3)
    linhas = [_secao_circuito()]
    if len(proximos) > 1:
        linhas += ["", "Depois:"] + [f"• {c} · {t}" for c, t in proximos[1:]]
    return "\n".join(linhas)


def _secao_placar():
    feitas = tarefas.candidaturas_na_semana()
    meta = config.META_CANDIDATURAS_DIA * 5
    estudos = tarefas.estudos_na_semana()
    return (
        "📊 PLACAR DA SEMANA\n\n"
        f"Candidaturas: {feitas}/{meta}\n"
        f"Dias de estudo: {estudos}/5\n"
        "Primeiro aplicar, depois estudar. 'apliquei <nº>' e 'estudei' contam aqui."
    )


def _estudo_de_hoje():
    from datetime import date

    return config.ESTUDO_DO_DIA.get(date.today().isoformat(), config.ESTUDO_SEM_AGENDA)


def _secao_estudo():
    feito = " ✅ (já estudou hoje)" if tarefas.estudou_hoje() else ""
    return (
        f"📚 ESTUDO DE HOJE — responda: estudei{feito}\n\n"
        f"{_estudo_de_hoje()}\n\n"
        "1 hora, digitando junto com a aula. Travou 20 min? Pede dica pro Claude.\n"
        "No fim: commit e push no repositório estudos."
    )


def montar_digest():
    from datetime import date

    dias = ["Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo"]
    hoje = date.today()
    secoes = [
        f"☕ CAFÉ DO DEV — {dias[hoje.weekday()]}, {hoje:%d/%m}",
        _secao_placar(),
        _secao_vagas(),
        _secao_estudo(),
        _secao_circuito(),
    ]
    if config.MOSTRAR_ISSUES:
        secoes.append(_secao_issues())
    secoes += [
        _secao_desafios(),
        _secao_prs(),
        "Bom dia! Primeiro as candidaturas, depois o estudo. 🚀",
    ]
    return "\n\n———\n\n".join(secoes)


def montar_lista():
    linhas = ["📋 TUDO QUE ESTOU ACOMPANHANDO", ""]
    for tipo, titulo in (("vaga", "Vagas"), ("issue", "Issues"), ("desafio", "Desafios")):
        linhas.append(f"— {titulo} —")
        linhas += [_linha(i) for i in tarefas.itens(tipo=tipo)]
        linhas.append("")
    return "\n".join(linhas).strip()


def responder_comando(texto):
    """Interpreta uma mensagem recebida no Telegram (não diferencia maiúsculas)."""
    t = texto.strip()
    partes = t.split()
    low = t.lower()

    if low.startswith("apliquei"):
        if len(partes) >= 2 and partes[1].isdigit():
            item = tarefas.marcar_feito(int(partes[1]))
            if not item:
                return "Não achei esse número. Veja a lista com 'lista'."
            n = tarefas.registrar_candidatura()
            return f"✅ '{item['texto']}' marcada! Candidaturas na semana: {n}"
        return f"✅ Candidatura registrada! Na semana: {tarefas.registrar_candidatura()}"

    if low.startswith("feito"):
        if len(partes) >= 2 and partes[1].isdigit():
            item = tarefas.marcar_feito(int(partes[1]))
            return f"✅ Feito: {item['texto']}" if item else "Não achei esse número."
        return "Use assim: feito <número>"

    if low.startswith("add "):
        return f"✅ Desafio {tarefas.adicionar('desafio', t[4:].strip())} adicionado."

    if low.startswith("vaga "):
        return _adicionar_vaga(t[5:])

    if low in ("estudei", "estudo feito"):
        n = tarefas.registrar_estudo()
        return f"📚 Boa! Dias de estudo na semana: {n}/5. Não esquece do commit no estudos."

    if low.startswith("fiz"):
        codigo = _normalizar_desafio(partes[1]) if len(partes) >= 2 else None
        if not codigo:
            return "Use assim: fiz d07 (de d01 a d50)"
        n = tarefas.marcar_circuito(codigo)
        prox = _proximos_desafios(1)
        depois = f"\nPróximo: {prox[0][0]} · {prox[0][1]}" if prox else "\n🏆 Terminou os 50!"
        return f"🏁 {codigo} feito!\n{_barra(n, len(config.CIRCUITO))}{depois}"

    if low == "circuito":
        return _comando_circuito()

    if low in ("estudo", "hoje"):
        return f"📚 Estudo de hoje:\n{_estudo_de_hoje()}"

    if low in ("lista", "tudo", "itens"):
        return montar_lista()
    if low == "vagas":
        return _secao_vagas()
    if low in ("resumo", "manha", "manhã"):
        return montar_digest()
    return AJUDA


def ler_telegram():
    """Processa as mensagens enviadas ao bot e responde cada uma."""
    offset = tarefas.obter_offset()
    processados = 0
    for update in obter_updates(offset):
        offset = update["update_id"] + 1
        texto = update.get("message", {}).get("text")
        if texto:
            enviar(responder_comando(texto))
            processados += 1
    tarefas.salvar_offset(offset)
    return processados


BRASILIA = timezone(timedelta(hours=-3))  # sem horário de verão desde 2019


def _resumo_automatico():
    """Envia o resumo se já passou das 7h e ainda não foi enviado hoje.

    O GitHub atrasa (ou pula) agendamentos, então o workflow tenta várias
    vezes de manhã; só a primeira tentativa que chegar depois das 7h envia.
    """
    agora = datetime.now(BRASILIA)
    hoje = agora.date().isoformat()
    if tarefas.resumo_enviado_em() == hoje:
        return "Resumo de hoje já foi enviado."
    if agora.hour < 7:
        return "Ainda não são 7h em Brasília."
    enviar(montar_digest())
    tarefas.marcar_resumo_enviado(hoje)
    return "Resumo enviado."


def main():
    comando = sys.argv[1] if len(sys.argv) > 1 else "manha"
    if comando == "manha":
        enviar(montar_digest())
        dia = datetime.now(BRASILIA).date().isoformat()
        tarefas.marcar_resumo_enviado(dia)
        print("Resumo enviado.")
    elif comando == "manha-auto":
        print(_resumo_automatico())
    elif comando == "ler":
        print(f"{ler_telegram()} mensagem(ns) processada(s).")
    elif comando == "lista":
        print(montar_lista())
    elif comando == "teste":
        enviar("✅ Teste do Café do Dev: funcionando!")
        print("Teste enviado.")
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
