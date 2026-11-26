"""
SATELITE_AUTH.PY

Módulo de autenticação Copernicus Data Space Ecosystem (CDSE)

Responsável por:
- Solicitar token OAuth2
- Armazenar token localmente
- Fornecer autenticação para consultas Sentinel-2
"""

import requests
import json
import os
from datetime import datetime
import satelite_config

# ==========================================================
# CONFIGURAÇÕES CDSE
# ==========================================================

TOKEN_URL = (
    "https://identity.dataspace.copernicus.eu/"
    "auth/realms/CDSE/protocol/openid-connect/token"
)

ARQUIVO_TOKEN = satelite_config.ARQUIVO_TOKEN

# ==========================================================
# AUTENTICAÇÃO
# ==========================================================

def autenticar(usuario, senha):

    dados = {

        "client_id": "cdse-public",

        "username": usuario,

        "password": senha,

        "grant_type": "password"

    }


    try:

        resposta = requests.post(
            TOKEN_URL,
            data=dados,
            timeout=20
        )


        if resposta.status_code != 200:

            return {

                "sucesso": False,

                "erro": resposta.text

            }


        token = resposta.json()


        salvar_token(
            usuario,
            token
        )


        return {

            "sucesso": True,

            "token": token

        }


    except Exception as erro:

        return {

            "sucesso": False,

            "erro": str(erro)

        }

# ----------------------------------------------------------
# Verificar token existente
# ----------------------------------------------------------

def token_valido():

    import json
    import os
    import time

    arquivo = ARQUIVO_TOKEN

    if not os.path.exists(arquivo):

        return False


    try:

        with open(
            arquivo,
            "r",
            encoding="utf-8"
        ) as f:

            dados = json.load(f)


        access_token = dados.get(
            "access_token"
        )


        if not access_token:

            return False


        partes = access_token.split(".")


        if len(partes) < 2:

            return False


        import base64


        payload = partes[1]


        payload += "=" * (
            4 - len(payload) % 4
        )


        dados_token = json.loads(
            base64.urlsafe_b64decode(payload)
        )


        expiracao = dados_token.get(
            "exp"
        )


        if not expiracao:

            return False


        if time.time() < expiracao:

            return True


        return False


    except Exception:

        return False


# ----------------------------------------------------------
# Renovar token usando refresh_token
# ----------------------------------------------------------

def renovar_token():

    if not os.path.exists(ARQUIVO_TOKEN):

        return False


    try:

        with open(
            ARQUIVO_TOKEN,
            "r",
            encoding="utf-8"
        ) as arquivo:

            dados = json.load(
                arquivo
            )


        refresh_token = dados.get(
            "refresh_token"
        )


        if not refresh_token:

            return False


        payload = {

            "client_id":
                "cdse-public",

            "grant_type":
                "refresh_token",

            "refresh_token":
                refresh_token

        }


        resposta = requests.post(
            TOKEN_URL,
            data=payload,
            timeout=20
        )

        print("\nHTTP:", resposta.status_code)
        print("Resposta de autenticação recebida.")
        #print(resposta.text)

        if resposta.status_code != 200:

            return False


        novo_token = resposta.json()


        salvar_token(
            dados.get("usuario"),
            novo_token
        )


        return True


    except Exception as erro:

        print("\nERRO:", erro)

        return False






# ==========================================================
# SALVAR TOKEN
# ==========================================================

def salvar_token(usuario, token):

    dados = {

        "usuario": usuario,

        "data_login": datetime.now().strftime(
            "%d/%m/%Y %H:%M:%S"
        ),

        "access_token": token.get(
            "access_token"
        ),

        "refresh_token": token.get(
            "refresh_token"
        ),

        "expires_in": token.get(
            "expires_in"
        )

    }


    with open(
        ARQUIVO_TOKEN,
        "w",
        encoding="utf-8"
    ) as arquivo:

        json.dump(
            dados,
            arquivo,
            indent=4
        )

# ----------------------------------------------------------
# Obter token válido
# ----------------------------------------------------------

def obter_token():

    if token_valido():

        with open(
            ARQUIVO_TOKEN,
            "r",
            encoding="utf-8"
        ) as arquivo:

            dados = json.load(
                arquivo
            )

        return dados["access_token"]


    else:

        if renovar_token():

            with open(
                ARQUIVO_TOKEN,
                "r",
                encoding="utf-8"
            ) as arquivo:

                dados = json.load(
                    arquivo
                )

            return dados["access_token"]


    return None

# ==========================================================
# VERIFICAR TOKEN EXISTENTE
# ==========================================================

def existe_token():

    return os.path.exists(
        ARQUIVO_TOKEN
    )
