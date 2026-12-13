#!/usr/bin/env python3
"""
Login de laboratório CORRIGIDO com consulta parametrizada.

A mesma interface de app_vulnerable.py, mas os valores são enviados
separadamente da consulta. O banco trata a entrada como dado, nunca
como parte do SQL.
"""
from __future__ import annotations

import sqlite3

from banco import criar_banco, hash_senha


def login(conexao: sqlite3.Connection, usuario: str, senha: str) -> tuple[str, str] | None:
    # ✅ CORRIGIDO: consulta parametrizada com placeholders (?).
    consulta = "SELECT usuario, perfil FROM usuarios WHERE usuario = ? AND senha_hash = ?"
    parametros = (usuario, hash_senha(senha))
    print(f"\n[SQL executado]\n{consulta}\n[Parâmetros] usuario={usuario!r}, senha_hash=<oculto>\n")
    return conexao.execute(consulta, parametros).fetchone()


def main() -> None:
    conexao = criar_banco()
    print("=== Laboratório de SQL Injection - versão corrigida ===")
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    resultado = login(conexao, usuario, senha)
    if resultado:
        print(f"[+] Login aceito: usuário={resultado[0]!r}, perfil={resultado[1]!r}")
    else:
        print("[-] Login recusado.")


if __name__ == "__main__":
    main()
