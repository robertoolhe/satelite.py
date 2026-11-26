"""
SATELITE_CONFIG.PY

Gerenciamento de configurações locais
do projeto SATELITE.PY
"""

import json
import os

PASTA_TOKENS = os.path.join(
    os.path.expanduser("~"),
    "googledrive",
    "codigos",
    "tokens"
)

ARQUIVO_LOGIN = os.path.join(
    PASTA_TOKENS,
    "sat_login.json"
)

ARQUIVO_TOKEN = os.path.join(
    PASTA_TOKENS,
    "sat_token.json"
)

# ----------------------------------------------------------
# Carregar credenciais salvas
# ----------------------------------------------------------

def carregar_login():

    if not os.path.exists(ARQUIVO_LOGIN):

        return {
            "usuario": "",
            "senha": "",
            "lembrar_usuario": True,
            "lembrar_senha": True
        }


    try:

        with open(
            ARQUIVO_LOGIN,
            "r",
            encoding="utf-8"
        ) as arquivo:

            return json.load(arquivo)


    except Exception:

        return {
            "usuario": "",
            "senha": "",
            "lembrar_usuario": True,
            "lembrar_senha": True
        }



# ----------------------------------------------------------
# Salvar credenciais
# ----------------------------------------------------------

def salvar_login(
    usuario,
    senha,
    lembrar_usuario,
    lembrar_senha
):

    dados = {

        "usuario":
            usuario if lembrar_usuario else "",

        "senha":
            senha if lembrar_senha else "",

        "lembrar_usuario":
            lembrar_usuario,

        "lembrar_senha":
            lembrar_senha
    }


    with open(
        ARQUIVO_LOGIN,
        "w",
        encoding="utf-8"
    ) as arquivo:

        json.dump(
            dados,
            arquivo,
            indent=4,
            ensure_ascii=False
        )
