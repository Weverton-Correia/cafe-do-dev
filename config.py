"""Configurações que você edita à mão (links, repositórios, seu usuário)."""

# Seu usuário do GitHub (usado para listar seus PRs abertos)
GITHUB_USER = "Weverton-Correia"

# Vagas ESPECÍFICAS que o bot acompanha (você marca com "apliquei <nº>").
# Cada item: ("descrição curta", "link")
VAGAS_FIXAS = [
    (
        "Analista de SOC N1 Jr (remoto, CLT) — Remotar",
        "https://remotar.com.br/job/175243/empregare.com/analista-de-soc-n1-jr",
    ),
    (
        "Skyone — Analista Seg. Info Jr (SOC)",
        "https://vaguinhas.com.br/vagas/analista-de-seguranca-da-informacao-junior-soc-skyone-37c1016cdd",
    ),
    (
        "Unifique — Analista de SOC Júnior",
        "https://www.alertavagasremotas.com.br/2026/09/vaga-home-office-na-unifique.html",
    ),
    (
        "Analista de SOC Júnior noturno — melhoresempregos",
        "https://www.melhoresempregos.com/vaga/analista-de-soc-junior-noturno/remoto/335866/",
    ),
    (
        "LWSA — Analista Seg. Info Jr",
        "https://remotar.com.br/job/170717/lwsa/analista-de-seguranca-da-informacao-junior",
    ),
]

# Links de BUSCA (não são acompanhados; servem para procurar mais vagas)
LINKS_BUSCA = [
    "Python júnior: https://br.indeed.com/q-desenvolvedor-python-junior-l-remote-vagas.html",
    "Segurança júnior: https://br.indeed.com/q-analista-de-seguran%C3%A7a-soc-j%C3%BAnior-l-remoto-vagas.html",
    "LinkedIn entry-level: https://www.linkedin.com/jobs/search/?keywords=analista%20de%20seguran%C3%A7a&location=Brasil&f_E=2",
    "Gupy: https://portal.gupy.io/",
]

# Repositórios onde o bot procura issues fáceis ("owner/repo")
REPOS_ISSUES = [
    "laramies/theHarvester",
    "prowler-cloud/prowler",
    "Pennyw0rth/NetExec",
    "PyCQA/bandit",
]

# Rótulos de issue considerados "fáceis / bons para começar"
LABELS_FACEIS = ["good first issue", "help wanted"]

# Quantas issues novas trazer por vez
QUANTAS_ISSUES = 2

# Meta de candidaturas por dia útil (usada no placar da semana)
META_CANDIDATURAS_DIA = 3
