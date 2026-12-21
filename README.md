# Café do Dev ☕

Assistente pessoal em Python que, toda manhã, manda no **Telegram** um resumo para a busca de emprego e para as contribuições open source. Você responde ao próprio bot para marcar o que já fez.

Feito para atacar um gargalo real: aplicar para vagas com constância. O resumo chega pronto todo dia, numerado, e você marca o que aplicou direto no chat.

> Só a biblioteca padrão do Python. Sem dependências externas.

## O que chega toda manhã

- **Placar da semana:** quantas candidaturas e quantos dias de estudo você registrou, contra a meta.
- **Vagas numeradas:** vagas específicas que o bot acompanha + links de busca em três trilhas: **dev Python remoto**, **AppSec/DevSecOps** e **SOC** (porta de entrada).
- **Estudo de hoje:** a aula e os desafios do dia, seguindo a trilha de estudo (`ESTUDO_DO_DIA` no `config.py`).
- **Circuito Dev:** quantos dos 50 desafios de Python você já fez e qual é o próximo (lista em `CIRCUITO` no `config.py`).
- **Issues fáceis** (liga/desliga com `MOSTRAR_ISSUES`): issues abertas e sem dono (`good first issue` / `help wanted`), puxadas da API do GitHub, ignorando as que já têm PR ou alguém chamou nos comentários.
- **Desafios:** sua lista de tarefas.
- **Seus PRs:** os pull requests que você tem abertos.

Cada item tem um **número**. Você marca respondendo ao bot.

## Comandos (respondendo ao bot no Telegram)

| Resposta | O que faz |
|---|---|
| `apliquei 3` | marca a **vaga 3** como aplicada (✅) e soma no placar |
| `estudei` | marca hoje como dia de estudo (soma no placar) |
| `estudo` | mostra o estudo de hoje |
| `fiz d07` | marca o **desafio d07** do Circuito Dev como feito (também vale `fiz 7`) |
| `circuito` | mostra o progresso do Circuito Dev e os próximos 3 desafios |
| `feito 9` | marca a **issue/desafio 9** como feito (✅) |
| `add estudar nmap` | cria um desafio novo |
| `vaga Dev Python Jr na X https://...` | adiciona uma vaga pra acompanhar (ganha número) |
| `lista` | mostra tudo com os números |
| `vagas` | mostra só as vagas |
| `resumo` | manda o resumo completo |

Não diferencia maiúsculas de minúsculas (`apliquei` = `Apliquei`).

## Configuração

1. Crie um bot com o [@BotFather](https://t.me/BotFather) e pegue o **token**.
2. Copie `.env.example` para `.env` e preencha `TELEGRAM_TOKEN` e `TELEGRAM_CHAT_ID`
   (o chat_id sai mandando um "oi" ao bot e lendo `getUpdates`).
3. Edite `config.py` com suas vagas, repositórios e usuário do GitHub.

> **O `.env` guarda segredos e está no `.gitignore`. Nunca suba ele.**

## Rodando sozinho de graça (GitHub Actions)

O `.github/workflows/cafe.yml` roda na nuvem, sem depender do seu PC:

- **10:00 UTC (7h de Brasília):** processa suas respostas e manda o resumo.
- **21:00 UTC (18h):** processa as respostas do dia.
- Botão **Run workflow** na aba *Actions* para rodar na hora.

Para funcionar, no seu repositório:
1. Em *Settings → Secrets and variables → Actions*, crie `TELEGRAM_TOKEN` e `TELEGRAM_CHAT_ID`.
2. Em *Settings → Actions → General → Workflow permissions*, marque **Read and write** (o bot salva o estado em `dados_tarefas.json`).

O `GITHUB_TOKEN` usado para ler as issues é o automático do Actions — não precisa criar.

## Uso no terminal

```
python cafe.py manha   # monta e envia o resumo
python cafe.py ler     # processa o que você respondeu ao bot
python cafe.py lista   # mostra os itens no terminal
python cafe.py teste   # envia uma mensagem de teste
```

## Como está organizado

| Arquivo | Responsabilidade |
|---|---|
| `config.py` | dados que você edita (vagas, repositórios, usuário) |
| `telegram_bot.py` | envia e lê mensagens; lê os segredos do `.env` ou do ambiente |
| `github_api.py` | busca issues fáceis e seus PRs na API do GitHub |
| `tarefas.py` | guarda os itens, o status e as candidaturas num JSON |
| `cafe.py` | junta tudo, monta o resumo e trata os comandos |

## Limitações e próximos passos

- As vagas de busca são **links**, não vagas raspadas: LinkedIn, Gupy e Indeed bloqueiam robôs.
- As respostas no Telegram são processadas nos horários agendados (não é instantâneo).
- Próximas fases: ler e-mail (recrutadores) e agenda do Google Calendar; lembrete de follow-up de candidatura sem resposta.
