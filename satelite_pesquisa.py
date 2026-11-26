#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
SATELITE_PESQUISA.PY

Consulta imagens Sentinel-2
via Copernicus Data Space STAC API

Responsabilidade:
- montar consulta
- enviar requisição
- retornar cena encontrada
"""


import requests


CATALOG_URL = (
    "https://catalogue.dataspace.copernicus.eu/"
    "stac/search"
)

# ==========================================================
# CONSULTAR IMAGEM
# ==========================================================

def consultar_imagem(
    token,
    bbox,
    nuvens,
    data_inicial=None,
    data_final=None
):

    headers = {

        "Authorization":
            "Bearer " + token,

        "Content-Type":
            "application/json"

    }
    
    consulta = {

        "collections": [
            "sentinel-2-l2a"
        ],

        "bbox": bbox,

        "limit": 1,

        "sortby": [
            {
                "field": "properties.datetime",
                "direction": "desc"
            }
        ]

    }


    if data_inicial:

        if data_final:

            consulta["datetime"] = (

                f"{data_inicial}/{data_final}"

            )

        else:

            consulta["datetime"] = (

                f"2015-06-23T00:00:00Z/{data_inicial}"

            )

    consulta["query"] = {

        "eo:cloud_cover": {

            "lte": nuvens

        }

    }

    resposta = requests.post(
        CATALOG_URL,
        headers=headers,
        json=consulta,
        timeout=30
    )

    print("\nConsulta enviada:")
    print(consulta)

    print("\nHTTP:", resposta.status_code)
    print(resposta.text)

    resposta.raise_for_status()


    dados = resposta.json()

    if not dados["features"]:

        if data_inicial:

            raise Exception(
                "Nenhuma imagem Sentinel-2 encontrada.\n\n"
                f"Data limite: {data_inicial}\n"
                f"Nuvens máximas: {nuvens}%"
            )

        else:

            raise Exception(
                "Nenhuma imagem Sentinel-2 encontrada."
            )


    return dados["features"][0]

