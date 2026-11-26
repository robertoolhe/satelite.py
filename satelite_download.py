#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
SATELITE_DOWNLOAD.PY

Primeiro download de imagem Sentinel-2
via Copernicus Data Space Ecosystem
"""

import json
import os
import requests
import math
from datetime import datetime

import satelite_auth
import satelite_config
import satelite_pesquisa

# ==========================================================
# CONFIGURAÇÕES
# ==========================================================

ARQUIVO_TOKEN = satelite_config.ARQUIVO_TOKEN

PASTA_IMAGENS = os.path.join(
    os.path.expanduser("~"),
    "Imagens",
    "satelite"
)

# ==========================================================
# GARANTIR TOKEN VÁLIDO
# ==========================================================

def obter_token_valido():

    token = satelite_auth.obter_token()

    if token:

        return token

    print("\nToken expirado.")

    dados = satelite_config.carregar_login()

    usuario = dados.get("usuario")

    senha = dados.get("senha")

    if not usuario or not senha:

        raise Exception(
            "Usuário ou senha não estão salvos."
        )

    print("Realizando novo login...")

    resultado = satelite_auth.autenticar(
        usuario,
        senha
    )

    if not resultado["sucesso"]:

        raise Exception(
            resultado["erro"]
        )

    token = satelite_auth.obter_token()

    if not token:

        raise Exception(
            "Não foi possível obter token."
        )

    return token

# ==========================================================
# LOCALIZAR PRODUTO SAFE PARA DOWNLOAD
# ==========================================================

def localizar_produto(imagem):

    assets = imagem["assets"]


    if "Product" not in assets:

        raise Exception(
            "Imagem não possui asset Product"
        )

    return assets["Product"]["href"]

# ==========================================================
# DOWNLOAD
# ==========================================================


def baixar(url, token, arquivo):

    headers = {
        "Authorization": "Bearer " + token,
        "Accept": "application/octet-stream"
    }

    print("\nPreparando download:")
    print(url)

    resposta = requests.get(
        url,
        headers=headers,
        stream=True,
        timeout=120,
        allow_redirects=True
    )

    print("\nHTTP:", resposta.status_code)

    resposta.raise_for_status()

    # ------------------------------------------------------
    # IDENTIFICAR TAMANHO TOTAL DO ARQUIVO
    # ------------------------------------------------------

    tamanho_esperado = resposta.headers.get(
        "Content-Length"
    )

    if tamanho_esperado:

        tamanho_esperado = int(tamanho_esperado)

        tamanho_mb = tamanho_esperado / (1024 * 1024)

        tamanho_gb = tamanho_esperado / (1024 * 1024 * 1024)

        print("\nTamanho total previsto:")

        if tamanho_gb >= 1:
            print(f"{tamanho_gb:.2f} GB")
        else:
            print(f"{tamanho_mb:.1f} MB")

    else:

        tamanho_esperado = None

        print("\nTamanho total não informado pelo servidor.")

    # ------------------------------------------------------
    # DOWNLOAD COM PROGRESSO
    # ------------------------------------------------------

    tamanho = 0

    try:

        with open(arquivo, "wb") as f:

            for bloco in resposta.iter_content(
                chunk_size=1024 * 1024
            ):

                if bloco:

                    f.write(bloco)

                    tamanho += len(bloco)

                    baixado_mb = tamanho / (1024 * 1024)

                    if tamanho_esperado:

                        percentual = (
                            tamanho / tamanho_esperado
                        ) * 100

                        total_mb = (
                            tamanho_esperado / (1024 * 1024)
                        )

                        print(
                            f"\rBaixados: {baixado_mb:.1f} / "
                            f"{total_mb:.1f} MB "
                            f"({percentual:.1f}%)",
                            end="",
                            flush=True
                        )

                    else:

                        print(
                            f"\rBaixados: {baixado_mb:.1f} MB",
                            end="",
                            flush=True
                        )

        print("\n")

        # --------------------------------------------------
        # CONFERIR TAMANHO FINAL
        # --------------------------------------------------

        if tamanho_esperado is not None:

            if tamanho != tamanho_esperado:

                raise Exception(
                    "Download incompleto!\n"
                    f"Esperado: {tamanho_esperado} bytes\n"
                    f"Recebido: {tamanho} bytes"
                )

        print("Download concluído.")

        print(
            f"Tamanho recebido: {tamanho / (1024 * 1024):.1f} MB"
        )

        print("Verificação de tamanho: OK")

        return arquivo

    finally:

        resposta.close()


# ==========================================================
# BAIXAR IMAGEM COMPLETA
# ==========================================================

def baixar_imagem(
    latitude,
    longitude,
    lado_km,
    nuvens,
    data_limite
):

    token = obter_token_valido()

    # ------------------------------------------------------
    # Converter área em km para coordenadas BBOX
    # ------------------------------------------------------

    meio = lado_km / 2.0


    delta_lat = meio / 111.32


    delta_lon = meio / (

        111.32 *

        math.cos(

            math.radians(
                latitude
            )

        )

    )


    bbox = [

        longitude - delta_lon,

        latitude - delta_lat,

        longitude + delta_lon,

        latitude + delta_lat

    ]


    print(
        "\nDEBUG DATA LIMITE RECEBIDA:",
        data_limite
    )

    try:

        data_limite = datetime.strptime(

            data_limite,

            "%d/%m/%Y"

        ).strftime(

            "%Y-%m-%dT23:59:59Z"

        )

    except Exception:

        pass


    print(
        "DEBUG DATA CONVERTIDA:",
        data_limite
    )
    
    imagem = satelite_pesquisa.consultar_imagem(

        token,

        bbox,

        nuvens,

        data_limite,

        None

    )
    
    url = localizar_produto(
        imagem
    )

    os.makedirs(
        PASTA_IMAGENS,
        exist_ok=True
    )

    arquivo = os.path.join(

        PASTA_IMAGENS,

        imagem["id"] + ".zip"

    )


    if os.path.exists(arquivo):

        tamanho = os.path.getsize(
            arquivo
        )


        if tamanho > 100000000:

            print(
                "\nArquivo existente válido:"
            )

            print(
                arquivo
            )

            print(
                f"Tamanho: {tamanho / 1024 / 1024:.1f} MB"
            )


        else:

            print(
                "\nArquivo incompleto."
            )

            print(
                "Refazendo download..."
            )

            arquivo = baixar(

                url,

                token,

                arquivo

            )


    else:

        arquivo = baixar(

            url,

            token,

            arquivo

        )


    
    return {

        "arquivo": arquivo,

        "imagem": imagem,

        "url": url

    }

# ==========================================================
# PROGRAMA PRINCIPAL
# ==========================================================

def main():

    print(
        "Baixando imagem..."
    )

    resultado = baixar_imagem(

        [
            -45.7,
            -23.2,
            -45.5,
            -23.0
        ],

        20

    )

    print(
        "\nImagem encontrada:"
    )

    print(
        resultado["imagem"]["id"]
    )

    print(
        "\nArquivo salvo:"
    )

    print(
        resultado["arquivo"]
    )


if __name__ == "__main__":

    main()
