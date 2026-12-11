# Kit do curso "O agente que faz" (Formação Competência com Agentes · curso 1 de 15)

![ARCKHÉ AI](capa/capa.png)


Material prático do curso ARCKHÉ AI (aberto e gratuito) que ensina a usar o Claude Code no terminal.
Cada aula é uma tag: `git checkout aula3` deixa a pasta como ela fica na aula 3. Nada aqui usa chave de API:
o Claude Code roda pela sua assinatura e a "API" da aula 7 é uma API de treino que roda só no seu computador.

| pasta / arquivo | o que é | entra na tag |
|---|---|---|
| `checar.py` | confere o "pronto quando" de cada aula, sem chamar modelo | aula1 |
| `prompts/` | os pedidos prontos de cada aula | aula1 em diante |
| `padaria/` | projeto pequeno em Python (pedidos, estoque, relatório) com um erro de propósito | aula2 |
| `padaria/.claude/settings.json` | trava que impede o Claude de ler o `.env` | aula3 |
| `api-local/` | API da Padaria de treino (`servidor.py`) e a documentação (`DOCS.md`) | aula7 |
| `solucao/aula7/` | um CLI pronto, o CLAUDE.md com a linha-gatilho e uma skill de 3 linhas | aula7 |

## Começar

    cd ~ && git clone https://github.com/linnoff88-dev/arckhe-formacao-competencia-fundamentos-kit fundamentos-kit
    cd fundamentos-kit && git checkout -q aula1 && python3 checar.py ambiente

Precisa de: Claude Code instalado e logado (plano pago com Claude Code), Python 3 e git. No Windows, use o WSL
ou o Git Bash.

## O processo, do início ao fim

1. 🧠 Aula 1: classificar 4 tarefas suas em chat, cowork ou code → `python3 checar.py aula1 minhas-tarefas.md`.
2. 🧠 Aula 2: instalar, entrar na pasta `padaria/` e abrir o `claude` ali → `python3 ../checar.py pasta`.
3. 🧠 Aula 3: travar o `.env` e ver o Claude recusar a leitura → `claude -p … --output-format json | python3 ../checar.py negado`.
4. 🧠 Aula 4: uma tarefa por sessão, com nome (`claude -n`, `/context`, `/clear`, `claude --resume`).
5. 🤖 Aula 5: pedir o conserto com "pronto quando" (`claude -p` com `prompts/aula5-pedido.md`) → `python3 ../checar.py aula5`.
6. 🤖 Aula 6: inventário do projeto e plano antes de mudar → `checar.py aula6` e `checar.py intacto`.
7. ⚙️ Aula 7: subir a API local, pedir o CLI ao Claude, testar numa sessão limpa → `python3 checar.py aula7 meu-cli/padaria`.

🧠 você no terminal · 🤖 `claude -p` · ⚙️ script local.