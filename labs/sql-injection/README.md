# Laboratório de SQL Injection

App de login minimalista para estudar **SQL Injection** e validar a correção. Tudo roda local, com banco SQLite em memória e dados fictícios.

> ⚠️ `app_vulnerable.py` é vulnerável **de propósito**. Não copie esse padrão para nenhum projeto real.

## Arquivos

| Arquivo | Papel |
|---|---|
| `banco.py` | Cria o banco em memória com três usuários fictícios |
| `app_vulnerable.py` | Login que concatena a entrada na consulta SQL (falha proposital) |
| `app_fixed.py` | Login com consulta parametrizada (correção) |
| `test_sqli.py` | Comprova a falha no código vulnerável e a correção no código corrigido |

## Como reproduzir a falha

```powershell
python app_vulnerable.py
```

```text
Usuário: admin' --
Senha: qualquer-coisa
```

O trecho `--` comenta o resto da linha SQL, incluindo a verificação de senha. O login entra como `admin` sem saber a senha.

## Como validar a correção

```powershell
python test_sqli.py
```

Saída esperada (resumo):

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

## Por que a consulta parametrizada resolve?

Em `app_fixed.py` a consulta é enviada com `?` e os valores vão separados:

```python
consulta = "SELECT usuario, perfil FROM usuarios WHERE usuario = ? AND senha_hash = ?"
conexao.execute(consulta, (usuario, hash_senha(senha)))
```

O banco compila o SQL **antes** de receber os valores. A entrada `admin' --` vira um nome de usuário literal, não parte do comando.

## O que a correção NÃO resolve

- Senhas com SHA-256 simples: use **Argon2/bcrypt/scrypt** em aplicações reais.
- Falta de rate limit, MFA e bloqueio por tentativas.
- Usuário do banco com privilégios demais.
- Logs que expõem dados sensíveis.
- Outras falhas (XSS, IDOR, command injection...).

Ela resolve a SQL Injection **neste ponto**; defesa em profundidade continua necessária.

## Uso responsável

Este laboratório é seu, local e com dados fictícios. Para a análise completa no formato da skill, veja [`docs/exemplo-analise-sqli.md`](../../docs/exemplo-analise-sqli.md).
