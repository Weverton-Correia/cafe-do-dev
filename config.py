"""Configurações que você edita à mão (links, repositórios, seu usuário)."""

# Seu usuário do GitHub (usado para listar seus PRs abertos)
GITHUB_USER = "Weverton-Correia"

# Meta: virar dev Python com foco em segurança, remoto (liberdade geográfica).
# Trilhas: 1) dev Python júnior remoto  2) AppSec / DevSecOps  3) SOC (porta de entrada).

# Vagas ESPECÍFICAS que o bot acompanha (você marca com "apliquei <nº>").
# Cada item: ("descrição curta", "link"). Vaga nova aqui entra no próximo resumo.
# Pelo Telegram também dá: "vaga <descrição> <link>".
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

# Links de BUSCA (não são acompanhados; servem para procurar mais vagas).
# No LinkedIn: f_E=2 = nível júnior/estágio, f_E=3 = assistente, f_WT=2 = remoto, f_WT=3 = híbrido.
LINKS_BUSCA = [
    # 1) Dev Python remoto (alvo principal)
    "Dev Python — LinkedIn (júnior, remoto): https://www.linkedin.com/jobs/search/?keywords=desenvolvedor%20python&location=Brasil&f_E=2&f_WT=2",
    "Dev Python — Indeed (júnior, remoto): https://br.indeed.com/q-desenvolvedor-python-junior-l-remote-vagas.html",
    "Dev Python — Programathor: https://programathor.com.br/jobs-python",
    "Dev Python — Gupy: https://portal.gupy.io/job-search/term=python",
    # 2) AppSec / DevSecOps (dev + segurança)
    "AppSec/DevSecOps — LinkedIn (remoto): https://www.linkedin.com/jobs/search/?keywords=devsecops%20OR%20appsec&location=Brasil&f_E=2%2C3&f_WT=2",
    # 3) SOC (porta de entrada)
    "SOC — LinkedIn (júnior, remoto/híbrido): https://www.linkedin.com/jobs/search/?keywords=analista%20SOC&location=Brasil&f_E=2&f_WT=2%2C3",
    "SOC — Indeed (júnior, remoto): https://br.indeed.com/q-analista-de-seguran%C3%A7a-soc-j%C3%BAnior-l-remoto-vagas.html",
]

# Repositórios onde o bot procura issues fáceis ("owner/repo")
REPOS_ISSUES = [
    "SigmaHQ/pySigma",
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
