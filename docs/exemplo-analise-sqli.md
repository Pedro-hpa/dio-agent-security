# Exemplo de análise: SQL Injection no login

> Este é um **exemplo de referência**, escrito à mão, no formato que a skill `vulnerability-analysis` exige. Não é uma saída do agente. Serve para comparar o formato e o nível de detalhe esperados.

## Contexto

- **Alvo**: `labs/sql-injection/app_vulnerable.py` (login em Python + SQLite em memória).
- **Ambiente**: laboratório local, descartável, dados fictícios.
- **Exposição**: processo local (CLI). Não há servidor nem rede.
- **Autorização**: código do próprio projeto do curso.
- **Objetivo**: aprender a identificar, avaliar e corrigir a falha.

## Vulnerabilidade

- **Nome e CWE**: SQL Injection — CWE-89.
- **Local**: função `login()` em `app_vulnerable.py`, onde a entrada é interpolada na consulta com f-string.
- **Evidência (fato)**:

```python
consulta = (
    "SELECT usuario, perfil FROM usuarios "
    f"WHERE usuario = '{usuario}' AND senha_hash = '{hash_senha(senha)}'"
)
```

Com `usuario = "admin' --"` e qualquer senha, o SQL executado vira:

```sql
SELECT usuario, perfil FROM usuarios WHERE usuario = 'admin' --' AND senha_hash = '...'
```

O `--` comenta o restante da linha, incluindo a checagem de senha. O teste `test_sqli.py` confirma que o login retorna o usuário `admin`.

## Exploração (alto nível)

- **Premissa**: a entrada do formulário chega sem tratamento à string SQL.
- **Pré-condições**: acesso ao login; nenhuma senha válida necessária.
- **Impacto possível**: bypass de autenticação, leitura/alteração/exclusão de dados conforme os privilégios do banco, e execução de comandos se o banco permitir recursos perigosos.
- **O que foi testado de verdade**: apenas o bypass de autenticação, em banco local e fictício, sem alterar dados.

## Mapeamento

- **MITRE ATT&CK**: T1190 (Exploit Public-Facing Application) **se** o login estiver exposto em rede. Em CLI local, o ATT&CK não descreve bem o caso; ele descreve o comportamento do adversário, não a fraqueza.
- **CAPEC**: CAPEC-66 (SQL Injection).
- **CWE**: CWE-89.

## Risco

| Dimensão | Avaliação | Justificativa |
|---|---|---|
| **Impacto** | Alto técnico / Baixo no contexto | Bypass de autenticação e acesso a dados, mas o banco é em memória, fictício e local |
| **Probabilidade** | Baixa local / Alta se exposto | Exige acesso à máquina no CLI; em uma aplicação web pública, qualquer pessoa consegue tentar |
| **Severidade** | Média no laboratório | CVSS local: `AV:L/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N` = **7,8 (Alta)**. Se o mesmo login estivesse exposto na internet: `AV:N/...` = **9,1 (Crítica)** |

> A lição: a mesma falha muda de severidade conforme o contexto. CVSS mede impacto técnico; a criticidade do ativo ajusta a prioridade.

## Correção

- **Principal**: consulta parametrizada (`?` + tupla de parâmetros), como em `app_fixed.py`.
- **Defesa em profundidade**:
  - hashing forte de senhas (Argon2/bcrypt/scrypt) em vez de SHA-256;
  - usuário de banco com menor privilégio;
  - rate limit, MFA e bloqueio por tentativas;
  - logs sem dados sensíveis;
  - erros genéricos para o usuário.
- **O que não resolve**: parâmetros sozinhos não corrigem senhas fracas, autorização quebrada nem outros pontos de injeção. Procure **todas** as consultas, não só esta.

## Validação

- **Teste/cenário**: `python test_sqli.py` no laboratório.
- **Resultado**:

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

## Próximos passos

- Repetir o exercício com XSS e command injection.
- Adicionar rate limit e MFA ao laboratório e reavaliar.
- Levar a revisão para o fluxo de desenvolvimento (DevSecOps), como análise em cada alteração.
