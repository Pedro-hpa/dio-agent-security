#!/usr/bin/env python3
"""
Prova de conceito do laboratório:

1. credenciais válidas funcionam no código vulnerável;
2. a injeção "admin' --" autentica como admin (falha confirmada);
3. a correção mantém o login normal e bloqueia a mesma injeção.

Rode: python test_sqli.py
"""
from __future__ import annotations

from app_fixed import login as login_corrigido
from app_vulnerable import login as login_vulneravel
from banco import criar_banco

INJECAO_USUARIO = "admin' --"
SENHA_QUALQUER = "nao-importa"


def verificar(descricao: str, condicao: bool) -> None:
    if not condicao:
        raise AssertionError(f"FALHOU: {descricao}")
    print(f"[OK] {descricao}")


def main() -> None:
    print("== Código vulnerável ==")
    conexao = criar_banco()
    verificar(
        "credenciais válidas autenticam",
        login_vulneravel(conexao, "alice", "senha123") is not None,
    )
    verificar(
        "senha errada é rejeitada",
        login_vulneravel(conexao, "alice", "errada") is None,
    )
    resultado = login_vulneravel(conexao, INJECAO_USUARIO, SENHA_QUALQUER)
    verificar(
        "injeção 'admin' --' autentica como admin (falha confirmada)",
        resultado is not None and resultado[0] == "admin",
    )

    print("\n== Código corrigido ==")
    conexao = criar_banco()
    verificar(
        "credenciais válidas continuam funcionando",
        login_corrigido(conexao, "alice", "senha123") is not None,
    )
    verificar(
        "senha errada continua rejeitada",
        login_corrigido(conexao, "alice", "errada") is None,
    )
    verificar(
        "a mesma injeção NÃO autentica (correção validada)",
        login_corrigido(conexao, INJECAO_USUARIO, SENHA_QUALQUER) is None,
    )

    print("\nTodos os testes passaram.")


if __name__ == "__main__":
    main()
