#!/usr/bin/env python3
"""
Login de laboratório com SQL Injection PROPOSITAL.

AVISO: este arquivo é uma amostra VULNERÁVEL, feita para estudo.
Dados fictícios, banco em memória, sem rede. Não use em produção.

A falha está em montar a consulta SQL com f-string usando o que a pessoa
digitou. A versão corrigida está em app_fixed.py.
"""
from __future__ import annotations

import sqlite3

from banco import criar_banco, hash_senha


def login(conexao: sqlite3.Connection, usuario: str, senha: str) -> tuple[str, str] | None:
    # ❌ VULNERÁVEL: entrada do usuário concatenada direto no SQL.
    consulta = (
        "SELECT usuario, perfil FROM usuarios "
        f"WHERE usuario = '{usuario}' AND senha_hash = '{hash_senha(senha)}'"
    )
    print(f"\n[SQL executado]\n{consulta}\n")
    return conexao.execute(consulta).fetchone()


def main() -> None:
    conexao = criar_banco()
    print("=== Laboratório de SQL Injection (dados fictícios) ===")
    print("Tente usuário: admin' --   e qualquer senha.")
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    resultado = login(conexao, usuario, senha)
    if resultado:
        print(f"[+] Login aceito: usuário={resultado[0]!r}, perfil={resultado[1]!r}")
    else:
        print("[-] Login recusado.")


if __name__ == "__main__":
    main()
