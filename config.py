"""Configurações que você edita à mão (links, repositórios, seu usuário)."""

# Seu usuário do GitHub (usado para listar seus PRs abertos)
GITHUB_USER = "Weverton-Correia"

# Meta (22/12): DevOps / Cloud com tempero de segurança, remoto (liberdade geográfica).
# Trilhas: 1) DevOps / Cloud júnior  2) SRE júnior  3) Analista de Infra com cloud (ponte).

# Vagas ESPECÍFICAS que o bot acompanha (você marca com "apliquei <nº>").
# Cada item: ("descrição curta", "link"). Vaga nova aqui entra no próximo resumo.
# Pelo Telegram também dá: "vaga <descrição> <link>".
# (As 5 vagas de SOC saíram em 22/12, com a virada pra DevOps.)
VAGAS_FIXAS = []

# Links de BUSCA (não são acompanhados; servem para procurar mais vagas).
# No LinkedIn: f_E=2 = nível júnior/estágio, f_E=3 = assistente, f_WT=2 = remoto, f_WT=3 = híbrido.
LINKS_BUSCA = [
    # 1) DevOps / Cloud júnior (alvo principal)
    "DevOps — LinkedIn (júnior, remoto): https://www.linkedin.com/jobs/search/?keywords=devops&location=Brasil&f_E=2&f_WT=2",
    "Cloud — LinkedIn (júnior, remoto): https://www.linkedin.com/jobs/search/?keywords=cloud%20engineer%20OR%20analista%20cloud&location=Brasil&f_E=2&f_WT=2",
    "DevOps — Indeed (júnior, remoto): https://br.indeed.com/q-devops-junior-l-remoto-vagas.html",
    "DevOps — Gupy: https://portal.gupy.io/job-search/term=devops",
    # 2) SRE júnior
    "SRE — LinkedIn (júnior/assistente, remoto): https://www.linkedin.com/jobs/search/?keywords=SRE%20OR%20site%20reliability&location=Brasil&f_E=2%2C3&f_WT=2",
    # 3) Infra com cloud (ponte: usa a minha experiência de infra)
    "Infra + cloud — LinkedIn (remoto/híbrido): https://www.linkedin.com/jobs/search/?keywords=analista%20de%20infraestrutura%20cloud&location=Brasil&f_E=2%2C3&f_WT=2%2C3",
    "Infra + cloud — Gupy: https://portal.gupy.io/job-search/term=infraestrutura%20cloud",
]


# Estudo do dia (trilha do repositório "estudos": Curso em Vídeo, Mundos 1 e 2).
# Chave: data "AAAA-MM-DD". Responda "estudei" no Telegram quando terminar.
ESTUDO_DO_DIA = {
    # Etapa 1: Mundo 1 (recomeço em 17/12, prova em 23/12)
    "2026-12-17": "Mundo 1, aulas 1 a 4 e aula 6 · desafios 1 a 4 (print, input, variáveis, tipos)",
    "2026-12-18": "Mundo 1, aula 7 · desafios 5 a 15 (+ - * / // %, contas com dados reais)",
    "2026-12-19": "Mundo 1, aula 8 · desafios 16 a 21 (import, math, random)",
    "2026-12-20": "Opcional: refazer 2 desafios que você achou difíceis",
    "2026-12-21": "Mundo 1, aula 9 · desafios 22 a 27 (len, upper, split, in, fatiamento)",
    "2026-12-22": "Mundo 1, aula 10 · desafios 28 a 35 (if, else, comparações)",
    "2026-12-23": "🎓 PROVA DE SAÍDA do Mundo 1, sem consultar (trilha/1-mundo1.md)",
    # Etapa 2: férias, Mundo 2 (3 a 4 horas por dia)
    "2026-12-24": "Mundo 2, aula 12 · desafios 36 a 45 + chamados (elif, and, or, not)",
    "2026-12-25": "🎄 Natal: descanso",
    "2026-12-26": "Mundo 2, aula 13 · desafios 46 a 56 + o 'pior dia' partes B e C (for, range)",
    "2026-12-27": "Prática de for: refazer 3 desafios sem olhar + 3 exercícios de chamados",
    "2026-12-28": "Mundo 2, aula 14 · desafios 57 a 65 + senha e soma até parar (while)",
    "2026-12-29": "Mundo 2, aula 15 · desafios 66 a 71 (while True, break, continue)",
    "2026-12-30": "Mini projeto: menu de chamados (exercicios/chamados/menu.py)",
    "2026-12-31": "🎆 Revisão leve, só de manhã",
    "2027-01-01": "🎆 Ano Novo: descanso",
    "2027-01-02": "Pedir ao Claude 5 exercícios-surpresa de if e loops e resolver sem consultar",
    "2027-01-03": "Explicar linha por linha os if do seu PR #1683 (simple-invoicing)",
    "2027-01-04": "🎓 PROVA DE SAÍDA do Mundo 2, sem consultar (trilha/2-ferias-mundo2.md)",
}
# Quando o dia não está na lista acima
ESTUDO_SEM_AGENDA = "Siga a trilha no repositório estudos (Etapa 3: Mundo 3, em janeiro)"

# Issues: pausadas até terminar a Etapa 3 (regra 6 do plano de estudo).
# Volte pra True em fevereiro.
MOSTRAR_ISSUES = False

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

# Circuito Dev: os 50 desafios do repositório estudos (exercicios/circuito-dev/2-logica).
# Você responde 'fiz d07' e o resumo mostra quantos já fez e qual é o próximo.
CIRCUITO = [
    ("d01", "Chamado aberto"),
    ("d02", "Total do dia"),
    ("d03", "Média de atendimento"),
    ("d04", "Armazenamento"),
    ("d05", "Porta vizinha"),
    ("d06", "Tempo de download"),
    ("d07", "Uptime"),
    ("d08", "Par ou ímpar"),
    ("d09", "Disco cheio"),
    ("d10", "Login do AD"),
    ("d11", "Prioridade do chamado"),
    ("d12", "Maior de três"),
    ("d13", "Ordenar três"),
    ("d14", "Dias do mês"),
    ("d15", "Troco"),
    ("d16", "Tabuada"),
    ("d17", "Contagem do deploy"),
    ("d18", "Soma até zero"),
    ("d19", "Maior e menor"),
    ("d20", "Fatorial"),
    ("d21", "Primo"),
    ("d22", "Contar vogais"),
    ("d23", "Palíndromo"),
    ("d24", "Bloqueio de login"),
    ("d25", "Fibonacci até o limite"),
    ("d26", "Relatório de ping"),
    ("d27", "Senha forte"),
    ("d28", "Decimal para binário"),
    ("d29", "Binário para decimal"),
    ("d30", "Pirâmide"),
    ("d31", "MDC"),
    ("d32", "Raiz digital"),
    ("d33", "Caixa eletrônico"),
    ("d34", "Validar IPv4"),
    ("d35", "Validar CPF"),
    ("d36", "Mediana"),
    ("d37", "Sem repetidos"),
    ("d38", "Contar palavras"),
    ("d39", "Escala de plantão"),
    ("d40", "Cifra de César"),
    ("d41", "Anagrama"),
    ("d42", "Compactar (RLE)"),
    ("d43", "Descompactar (RLE)"),
    ("d44", "Chamados por técnico"),
    ("d45", "Matriz"),
    ("d46", "Força bruta no log"),
    ("d47", "Parênteses balanceados"),
    ("d48", "Bubble sort"),
    ("d49", "Busca binária"),
    ("d50", "Calculadora de sub-rede"),
]
