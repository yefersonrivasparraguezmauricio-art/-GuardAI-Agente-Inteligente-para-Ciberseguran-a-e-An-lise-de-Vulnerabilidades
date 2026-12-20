import hmac
import hashlib
import sqlite3


def fazer_login(usuario: str, senha: str) -> str:
    conexao = sqlite3.connect("banco_de_dados.db")
    try:
        cursor = conexao.cursor()
        # Consulta parametrizada: 'usuario' é tratado estritamente como dado, nunca como código SQL
        query = "SELECT password_hash, salt FROM usuarios WHERE username = ?"
        cursor.execute(query, (usuario,))
        resultado = cursor.fetchone()
    finally:
        conexao.close()

    if not resultado:
        return "Acesso Negado."

    hash_armazenado, salt = resultado
    hash_calculado = hashlib.pbkdf2_hmac(
        "sha256",
        senha.encode("utf-8"),
        salt,
        100_000,
    )

    # Comparação em tempo constante para mitigar timing attacks
    if hmac.compare_digest(hash_calculado, hash_armazenado):
        return "Acesso Permitido!"
    return "Acesso Negado."