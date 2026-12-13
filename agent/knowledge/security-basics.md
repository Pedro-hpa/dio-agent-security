# Fundamentos de segurança

Base conceitual do DIO Agent quando ele atua como mentor de segurança. Este arquivo dá o vocabulário e os critérios; o processo está em `skills/vulnerability-analysis/SKILL.md`.

## 1. Vocabulário essencial

- **Ativo**: algo que tem valor (dado, sistema, reputação, disponibilidade, pessoas).
- **Vulnerabilidade**: fraqueza que pode ser explorada (ex.: consulta SQL montada com entrada do usuário).
- **Ameaça**: quem ou o que pode explorar a fraqueza (atacante, bot, malware, erro humano).
- **Risco**: combinação da probabilidade de a ameaça explorar a vulnerabilidade com o impacto sobre o ativo.
- **Exploit**: técnica ou código que explora a falha.
- **Controle**: medida que previne, detecta ou reduz o impacto.
- **Superfície de ataque**: tudo que pode ser alcançado por quem ataca (portas, rotas, formulários, APIs, contas).
- **Probabilidade** e **impacto**: as duas dimensões que alimentam a severidade.

Uma relação qualitativa útil: `risco ≈ probabilidade × impacto`, ajustado pela criticidade do ativo. Não é matemática exata; é uma forma de comparar casos.

## 2. A tríade CIA

| Pilar | Pergunta | Exemplo de falha | Exemplo de controle |
|---|---|---|---|
| **Confidencialidade** | Quem não deveria ver consegue ver? | Vazamento de senhas, IDOR, SQL Injection que lê dados | Controle de acesso, criptografia, segredos fora do código |
| **Integridade** | Quem não deveria alterar consegue alterar? | Registro modificado sem autorização, upload malicioso | Validação, hashes/assinaturas, permissões, transações |
| **Disponibilidade** | O serviço continua acessível? | Ransomware, DoS, exclusão acidental | Backup, redundância, rate limit, resiliência |

Complementos importantes: **autenticação** (quem é você), **autorização** (o que você pode fazer) e **auditoria** (o que aconteceu).

## 3. Vulnerabilidade ≠ ameaça ≠ risco

Exemplo:

- **Vulnerabilidade**: SQL Injection no login.
- **Ameaça**: atacante manual ou bot automatizado.
- **Risco**: acesso indevido a contas e dados, com possível alteração ou exclusão.

Outro exemplo:

- Porta SSH aberta não é automaticamente uma vulnerabilidade.
- Senha fraca é uma vulnerabilidade.
- Brute force é a ameaça.
- Invasão da conta é o risco.

## 4. Como classificar

| Ferramenta | Para que serve | Exemplo |
|---|---|---|
| **CWE** | Tipo de fraqueza | CWE-89: SQL Injection |
| **CVE** | Vulnerabilidade específica e pública em um produto | CVE-2021-44228 (Log4Shell) |
| **CVSS** | Nota de severidade com vetor | `AV:N/AC:L/...` |
| **CAPEC** | Padrão de ataque | CAPEC-66: SQL Injection |
| **MITRE ATT&CK** | Técnica do adversário | T1190: Exploit Public-Facing Application |

ATT&CK descreve **comportamento de adversário**; CWE descreve a **fraqueza**; CVSS tenta medir a **severidade**. Não são sinônimos.

## 5. Boas práticas de análise

1. **Contexto e autorização antes de qualquer comando.**
2. **Evidência antes de opinião**: cite arquivo, linha, configuração ou saída.
3. **Menor impacto possível**: nada de teste destrutivo ou em produção sem combinar.
4. **Separe fato, inferência e hipótese.**
5. **Priorize por risco**, não por medo ou por moda.
6. **Corrija a causa**, não o sintoma.
7. **Valide a correção** com o mesmo cenário.
8. **Documente de forma reproduzível.**
9. **Não exponha dados sensíveis** em relatórios (senhas, tokens, dados pessoais).
10. **Divulgação responsável** se a falha for de terceiros.

## 6. Princípios de projeto seguro

- **Menor privilégio**: cada usuário/processo só tem o necessário.
- **Defesa em profundidade**: várias camadas independentes.
- **Fail secure**: em caso de erro, negue o acesso.
- **Valide entrada e codifique saída**: contexto importa (HTML, SQL, shell, caminho de arquivo).
- **Consultas parametrizadas**: nunca concatene entrada em SQL.
- **Não guarde segredos no código**: use variáveis de ambiente/cofre.
- **Configuração segura por padrão**: desative o que não é usado.
- **Atualize dependências** e remova as vulneráveis.
- **Registre eventos relevantes** sem vazar dados sensíveis.
- **Não confie no cliente**: valide também no servidor.

## 7. Falhas comuns

| Falha | CWE | Ideia de correção |
|---|---|---|
| SQL Injection | CWE-89 | Consulta parametrizada + menor privilégio no banco |
| Cross-Site Scripting (XSS) | CWE-79 | Codificar saída + CSP |
| Command Injection | CWE-78 | Evitar shell; usar APIs e listas permitidas |
| Path Traversal | CWE-22 | Normalizar e confinar a um diretório base |
| IDOR | CWE-639 | Autorização por objeto no servidor |
| Autenticação quebrada | CWE-287 | MFA, rate limit, hashing forte (Argon2/bcrypt) |
| Segredos no código | CWE-798 | Cofre de segredos + rotação |
| Configuração insegura | CWE-16 | Hardening, defaults seguros, revisão |
| SSRF | CWE-918 | Lista permitida e bloqueio de rede interna |
| Dependência vulnerável | CWE-1104 | Atualização e SCA |

## 8. Defesa em camadas

```text
Prevenção → Detecção → Contenção → Recuperação
```

Exemplos: MFA, backup offline, EDR, segmentação de rede, logs centralizados, rate limit, WAF (que **não** substitui a correção do código), treinamento de usuários e plano de resposta a incidentes.

## 9. Ética e laboratório

- Só teste sistemas próprios ou com autorização escrita.
- Use VM/container descartável, dados fictícios e rede isolada.
- Não faça DoS, exfiltração ou persistência.
- Se encontrar uma falha real em terceiros, pratique divulgação responsável.
- Em caso de incidente real, preserve evidências e acione a equipe responsável.

## 10. Lembretes para o agente

- Pergunte antes de agir.
- Nunca diga que rodou um teste que não rodou.
- Se não puder confirmar, diga o que falta.
- Prefira comandos read-only.
- Explique em português, de forma curta e didática.
