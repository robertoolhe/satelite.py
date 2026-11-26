#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
SATELITE_PREVIEW.PY

Responsável por gerar previews
das imagens Sentinel-2.
"""

import zipfile
import tempfile
import os

import rasterio
from rasterio.windows import from_bounds
from rasterio.warp import transform

from PIL import Image
from PIL import ImageTk

# ==========================================================
# PREVIEW SENTINEL-2
# ==========================================================

def localizar_tci(
    arquivo_zip
):

    with zipfile.ZipFile(
        arquivo_zip,
        "r"
    ) as z:


        for nome in z.namelist():

            if nome.endswith(
                "_TCI_10m.jp2"
            ):

                return nome


    return None



def carregar_preview(
    arquivo_zip,
    largura=420
):

    tci = localizar_tci(
        arquivo_zip
    )


    if not tci:

        raise Exception(
            "Imagem TCI_10m não encontrada"
        )


    pasta_temp = tempfile.mkdtemp()


    with zipfile.ZipFile(
        arquivo_zip,
        "r"
    ) as z:

        z.extract(
            tci,
            pasta_temp
        )


    caminho = os.path.join(
        pasta_temp,
        tci
    )


    pil = Image.open(
        caminho
    )


    pil = pil.convert(
        "RGB"
    )


    altura = int(
        pil.height *
        largura /
        pil.width
    )


    pil = pil.resize(

        (
            largura,
            altura
        ),

        Image.Resampling.LANCZOS

    )


    return ImageTk.PhotoImage(
        pil
    )


# ==========================================================
# PREVIEW COM RECORTE GEOGRÁFICO
# ==========================================================

def carregar_preview_recorte(
    arquivo_zip,
    latitude,
    longitude,
    lado_km,
    largura=800,
    nome_local="local",
    data_imagem="data",
    nuvens=0
):

    tci = localizar_tci(
        arquivo_zip
    )


    if not tci:

        raise Exception(
            "TCI_10m não encontrado"
        )


    pasta_temp = tempfile.mkdtemp()


    with zipfile.ZipFile(
        arquivo_zip,
        "r"
    ) as z:

        z.extract(
            tci,
            pasta_temp
        )


    caminho = os.path.join(
        pasta_temp,
        tci
    )


    with rasterio.open(
        caminho
    ) as src:


        x, y = transform(

            "EPSG:4326",

            src.crs,

            [longitude],

            [latitude]

        )


        x = x[0]

        y = y[0]


        meio = (

            lado_km * 1000

        ) / 2


        bbox = {

            "left":
                x - meio,

            "bottom":
                y - meio,

            "right":
                x + meio,

            "top":
                y + meio

        }


        janela = from_bounds(

            bbox["left"],

            bbox["bottom"],

            bbox["right"],

            bbox["top"],

            src.transform

        )


        imagem = src.read(

            window=janela

        )

        if imagem.size == 0:

            raise Exception(
                "Recorte vazio. Coordenada fora da imagem."
            )

    imagem = imagem.transpose(
        1,
        2,
        0
    )


    pil = Image.fromarray(
        imagem
    )


    pil = pil.convert(
        "RGB"
    )


    altura = int(

        pil.height *

        largura /

        pil.width

    )

    if pil.width > 0:

        altura = int(

            pil.height *

            largura /

            pil.width

        )

    else:

        altura = largura


    pil = pil.resize(

        (
            largura,
            altura
        ),

        Image.Resampling.LANCZOS

    )


    # ------------------------------------------------------
    # Salvar preview em disco
    # ------------------------------------------------------

    pasta_preview = os.path.join(
        os.path.expanduser("~"),
        "Imagens",
        "satelite"
    )

    os.makedirs(
        pasta_preview,
        exist_ok=True
    )

    nome_preview = (
        f"{nome_local}_"
        f"{data_imagem.replace('/','-')}_"
        f"{lado_km:.0f}km_"
        f"{nuvens:.0f}nuv_"
        f"{latitude:.6f}_"
        f"{longitude:.6f}.png"
    )


    caminho_preview = os.path.join(
        pasta_preview,
        nome_preview
    )


    pil.save(
        caminho_preview
    )


    print(
        "Preview salvo:",
        caminho_preview
    )


    return ImageTk.PhotoImage(
        pil
    )
