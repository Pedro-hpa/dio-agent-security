# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidade](skills/vulnerability-analysis/SKILL.md) | Analisa falhas de segurança, avalia risco e valida correções | "Analise este login e me diga o risco." |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 🛡️ Especialização: análise de vulnerabilidades

Esta versão do DIO Agent foi especializada como **mentor de AppSec e defesa**. Em vez de responder direto, o agente entende o contexto, confirma a evidência, avalia impacto/probabilidade/severidade e orienta a correção com validação.

### Por quê

Uma resposta genérica ("tem SQL Injection, use parâmetros") não forma ninguém. A especialização faz o agente **perguntar antes de agir** (alvo, ambiente, exposição, autorização) e **explicar o risco**, que é o que um profissional de segurança faz antes de tocar em qualquer sistema.

### Arquivos criados ou alterados

| Arquivo | O que mudou |
|---|---|
| `skills/vulnerability-analysis/SKILL.md` | Nova skill com o processo de análise em 10 passos e um template de relatório |
| `skills/vulnerability-analysis/README.md` | Explicação da skill para pessoas |
| `agent/knowledge/security-basics.md` | Vocabulário (vulnerabilidade, ameaça, risco), tríade CIA, classificação e boas práticas |
| `agent/persona.md` | Faceta de segurança: perguntar antes de agir, separar fato de hipótese, corrigir pela causa |
| `AGENTS.md` | Registro da skill na tabela e do novo arquivo de conhecimento |
| `README.md` | Esta seção e a skill na tabela de skills |
| `labs/sql-injection/` | App vulnerável, app corrigido e teste que comprova a correção |
| `docs/exemplo-analise-sqli.md` | Exemplo de relatório de análise no formato da skill |
| `docs/cenario-contexto.md` | Cenário para testar se o agente pergunta o contexto antes de comandos |

### Como rodar no harness

1. Instale o Hermes conforme a [documentação oficial](https://hermes-agent.nousresearch.com/docs).
2. Abra o terminal **na pasta do projeto** (a que tem `AGENTS.md`) e rode `hermes`.
3. Peça a análise, por exemplo:

```text
Como especialista em AppSec, analise o arquivo
labs/sql-injection/app_vulnerable.py, explique a falha,
mapeie no MITRE ATT&CK e avalie o risco.
```

4. Depois peça a correção e uma nova varredura para validar.
5. Para testar o contexto: `Tenho um servidor Ubuntu de laboratório exposto na internet e quero saber se ele está seguro.` O agente deve **perguntar** antes de sugerir comandos.

> O Hermes não estava disponível no ambiente onde este repositório foi montado, então as conversas com o agente ainda precisam ser rodadas por você. O laboratório de SQL Injection foi executado e validado localmente.

### A melhoria escolhida

**Formato único de análise**, com impacto, probabilidade e severidade, para comparar casos. O template está no passo 9 do `SKILL.md` e um exemplo preenchido está em [`docs/exemplo-analise-sqli.md`](docs/exemplo-analise-sqli.md).

### Laboratório de SQL Injection

```powershell
cd labs/sql-injection
python test_sqli.py
```

O teste confirma a falha no código vulnerável e a correção no código parametrizado:

```text
== Código vulnerável ==
[OK] credenciais válidas autenticam
[OK] senha errada é rejeitada
[OK] injeção 'admin' --' autentica como admin (falha confirmada)

== Código corrigido ==
[OK] credenciais válidas continuam funcionando
[OK] senha errada continua rejeitada
[OK] a mesma injeção NÃO autentica (correção validada)

Todos os testes passaram.
```

Veja [`labs/sql-injection/README.md`](labs/sql-injection/README.md) para reproduzir manualmente.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe (DIO e fundamentos de segurança)
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
├── labs/                    Exercícios de segurança em ambiente controlado
└── docs/
    ├── glossary.md          Glossário de termos
    ├── youcom-mcp.md        Como conectar a busca do You.com
    ├── exemplo-analise-sqli.md  Exemplo de relatório de análise
    └── cenario-contexto.md   Checklist de contexto antes de comandos
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
