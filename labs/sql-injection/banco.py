"""
Banco de dados fictício do laboratório de SQL Injection.

Tudo em memória: nada é gravado em disco e nada sai da máquina.
Senhas de exemplo são públicas e óbvias de propósito.
"""
from __future__ import annotations

import hashlib
import sqlite3

USUARIOS_DEMO = [
    ("admin", "admin123", "administrador"),
    ("alice", "senha123", "analista"),
    ("bob", "qwerty", "estagiario"),
]


def hash_senha(senha: str) -> str:
    # SHA-256 apenas para o laboratório. Em produção use Argon2, bcrypt ou scrypt.
    return hashlib.sha256(senha.encode("utf-8")).hexdigest()


def criar_banco() -> sqlite3.Connection:
    conexao = sqlite3.connect(":memory:")
    conexao.execute(
        "CREATE TABLE usuarios ("
        "id INTEGER PRIMARY KEY, "
        "usuario TEXT UNIQUE, "
        "senha_hash TEXT, "
        "perfil TEXT)"
    )
    for usuario, senha, perfil in USUARIOS_DEMO:
        conexao.execute(
            "INSERT INTO usuarios (usuario, senha_hash, perfil) VALUES (?, ?, ?)",
            (usuario, hash_senha(senha), perfil),
        )
    conexao.commit()
    return conexao
