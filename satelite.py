#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
============================================================

SATELITE.PY 

GUI + Controller do sistema Sentinel-2

Versão : 1.00
Módulo  : 01/10 - GUI + Controller

Descrição:
Interface gráfica e controlador principal para
pesquisa, download, processamento e exportação
de imagens Sentinel-2 via Copernicus Data Space.

Projeto:
TUNE Gestão Patrimonial

============================================================

Histórico:

1.00
- Criação inicial do projeto.
- Estrutura Tkinter.
- Preparação para integração Copernicus.

============================================================
"""

# ==========================================================
# ARQUITETURA DO SISTEMA
# ==========================================================
#
# satelite.py
#     GUI + Controller principal
#
# satelite_config.py
#     Configurações persistentes
#
# satelite_auth.py
#     Autenticação Copernicus / gerenciamento de token
#
# satelite_utils.py
#     Funções auxiliares compartilhadas
#
# satelite_pesquisa.py
#     Consulta STAC API Copernicus
#     Pesquisa e seleção de cenas Sentinel-2
#
# satelite_download.py
#     Download dos produtos Sentinel-2 SAFE
#
# satelite_recorte.py
#     Recorte espacial de arquivos GeoTIFF
#
# satelite_preview.py
#     Geração de pré-visualização das imagens
#
# satelite_processamento.py
#     Processamento raster:
#     NDVI, NDWI, NBR e outros índices
#
# satelite_ia.py
#     Módulo futuro de inteligência artificial
#
# satelite_export.py
#     Exportação:
#     PNG, KMZ, GeoTIFF e outros formatos
#
# ==========================================================

# ==========================================================
# FLUXO PRINCIPAL DE DADOS
# ==========================================================
#
# Usuário
#    |
#    v
# satelite.py
# GUI + Controller
#    |
#    v
# satelite_pesquisa.py
# Consulta STAC / seleciona cena
#    |
#    v
# satelite_download.py
# Baixa produto SAFE
#    |
#    v
# satelite_recorte.py
# Recorta área desejada
#    |
#    v
# satelite_preview.py
# Exibe imagem
#    |
#    v
# satelite_processamento.py
# Calcula índices
#    |
#    v
# satelite_export.py
# Gera arquivos finais
#
# ==========================================================

# ==========================================================
# IMPORTS
# ==========================================================

import os
import shutil

import tkinter as tk
from tkinter import ttk

from datetime import datetime

import satelite_config
import satelite_auth
import satelite_utils

import satelite_pesquisa
import satelite_download

import satelite_recorte
import satelite_preview

import satelite_processamento
import satelite_ia
import satelite_export

# ==========================================================
# CONFIGURAÇÕES GERAIS
# ==========================================================

VERSAO = "1.00"

TITULO_JANELA = (
    "SATELITE.PY v" + VERSAO +
    "\nConsulta automática de imagens Sentinel-2"
)

TAMANHO_JANELA = "1600x900"

# ==========================================================
# CLASSE PRINCIPAL
# ==========================================================

class SateliteApp:
    """
    Classe principal da aplicação.
    """

    # ------------------------------------------------------
    # FUNÇÃO F001
    # Inicialização da aplicação
    # ------------------------------------------------------

    def __init__(self, janela):

        self.janela = janela

        self.configurar_janela()

        self.montar_interface()

        self.carregar_configuracoes()
        
        self.verificar_autenticacao()

    # ------------------------------------------------------
    # FUNÇÃO F001B
    # Carregar configurações salvas
    # ------------------------------------------------------

    def carregar_configuracoes(self):

        try:

            config = satelite_config.carregar_login()


            if config:

                self.usuario_copernicus.set(
                    config.get("usuario", "")
                )


                self.senha_copernicus.set(
                    config.get("senha", "")
                )


                self.lembrar_usuario.set(
                    config.get(
                        "lembrar_usuario",
                        True
                    )
                )


                self.lembrar_senha.set(
                    config.get(
                        "lembrar_senha",
                        True
                    )
                )


        except Exception as erro:

            print(
                "Erro carregando configurações:",
                erro
            )


    # ------------------------------------------------------
    # Verificar autenticação existente
    # ------------------------------------------------------

    def verificar_autenticacao(self):

        try:

            if satelite_auth.token_valido():

                self.status_login.set(
                    "🟢 Autenticado"
                )

            else:

                self.status_login.set(
                    "🔴 Não autenticado"
                )


        except Exception as erro:

            self.status_login.set(
                "🔴 Erro token"
            )

            print(
                "Erro verificando token:",
                erro
            )

    # ------------------------------------------------------
    # FUNÇÃO F002
    # Configuração inicial da janela
    # ------------------------------------------------------

    def configurar_janela(self):

        self.janela.title(TITULO_JANELA)

        self.janela.geometry(TAMANHO_JANELA)

        self.janela.resizable(
            True,
            True
        )

    # ----------------------------------------------------------
    # FUNÇÃO F003
    # Criar estrutura principal da interface
    # ----------------------------------------------------------

    def criar_interface(self):

        # Frame principal que conterá todos os elementos
        self.frame_principal = ttk.Frame(
            self.janela,
            padding=20
        )

        self.frame_principal.pack(
            fill="both",
            expand=True
        )

        # ------------------------------------------------------
        # Configuração das colunas principais
        # ------------------------------------------------------

        self.frame_principal.columnconfigure(
            0,
            weight=0
        )

        self.frame_principal.columnconfigure(
            1,
            weight=0
        )

        self.frame_principal.columnconfigure(
            2,
            weight=1,
            minsize=900
        )


    # ----------------------------------------------------------
    # FUNÇÃO F004
    # Criar variáveis dos campos
    # ----------------------------------------------------------

    def criar_variaveis(self):

        self.nome_local = tk.StringVar()

        self.coordenadas = tk.StringVar(
            value="-23.107814404947863,-45.709703029142396"
        )

        self.tamanho_area = tk.StringVar(
            value="0.7"
        )

        self.limite_nuvens = tk.StringVar(
            value="10"
        )

        self.data_pesquisa = tk.StringVar(
            value=datetime.now().strftime("%d/%m/%Y")
        )

        self.label_coordenadas_convertidas = tk.StringVar(
            value="Latitude/Longitude:"
        )

        self.valor_coordenadas_convertidas = tk.StringVar(
            value="--"
        )

        self.status_pesquisa = tk.StringVar(
            value="Aguardando pesquisa..."
        )
        
        self.info_local = tk.StringVar(
            value="--"
        )

        self.info_latitude = tk.StringVar(
            value="--"
        )

        self.info_longitude = tk.StringVar(
            value="--"
        )

        self.info_area = tk.StringVar(
            value="--"
        )

        self.info_data = tk.StringVar(
            value="--"
        )

        self.info_nuvens = tk.StringVar(
            value="--"
        )
        
        self.info_produto = tk.StringVar(
            value="--"
        )

        self.info_data_imagem = tk.StringVar(
            value="--"
        )

        self.info_resolucao = tk.StringVar(
            value="--"
        )
        
        self.preview_imagem = None

        # ------------------------------------------------------
        # Conta Copernicus
        # ------------------------------------------------------

        self.usuario_copernicus = tk.StringVar()

        self.senha_copernicus = tk.StringVar()

        self.lembrar_usuario = tk.BooleanVar(
            value=True
        )

        self.lembrar_senha = tk.BooleanVar(
            value=True
        )

        self.mostrar_senha = tk.BooleanVar(
            value=False
        )

        self.status_login = tk.StringVar(
            value="🔴 Não autenticado"
        )



    # ----------------------------------------------------------
    # FUNÇÃO F005
    # Criar campos básicos
    # ----------------------------------------------------------

    def criar_campos_basicos(self):

        # ------------------------------------------------------
        # Nome do local
        # ------------------------------------------------------

        ttk.Label(
            self.frame_principal,
            text="Nome do local"
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=5,
            pady=5
        )

        self.entry_nome = ttk.Entry(
            self.frame_principal,
            textvariable=self.nome_local,
            width=20
        )

        self.entry_nome.grid(
            row=0,
            column=1,
            sticky="w",
            padx=5,
            pady=5
        )
        
        # ------------------------------------------------------
        # Área de pesquisa
        # ------------------------------------------------------

        ttk.Label(
            self.frame_principal,
            text="Área (km x km)"
        ).grid(
            row=3,
            column=0,
            sticky="w",
            padx=5,
            pady=5
        )


        self.entry_area = ttk.Entry(
            self.frame_principal,
            textvariable=self.tamanho_area
        )

        self.entry_area.grid(
            row=3,
            column=1,
            sticky="w",
            padx=5,
            pady=5
        )


        # ------------------------------------------------------
        # Limite de nuvens
        # ------------------------------------------------------

        ttk.Label(
            self.frame_principal,
            text="Limite de nuvens (%)"
        ).grid(
            row=4,
            column=0,
            sticky="w",
            padx=5,
            pady=5
        )


        self.entry_nuvens = ttk.Entry(
            self.frame_principal,
            textvariable=self.limite_nuvens
        )

        self.entry_nuvens.grid(
            row=4,
            column=1,
            sticky="w",
            padx=5,
            pady=5
        )


        # ------------------------------------------------------
        # Opções de data
        # ------------------------------------------------------


        # ------------------------------------------------------
        # Data limite da pesquisa
        # ------------------------------------------------------

        ttk.Label(
            self.frame_principal,
            text="Pesquisar nessa data ou antes:"
        ).grid(
            row=5,
            column=0,
            sticky="w",
            padx=5,
            pady=5
        )


        self.entry_data = ttk.Entry(
            self.frame_principal,
            textvariable=self.data_pesquisa,
            width=10
        )

        self.entry_data.grid(
            row=5,
            column=1,
            sticky="w",
            padx=5,
            pady=5
        )
        
        # ------------------------------------------------------
        # Conta Copernicus
        # ------------------------------------------------------

        self.frame_login = ttk.LabelFrame(
            self.frame_principal,
            text="Conta Copernicus",
            padding=10
        )

        self.frame_login.grid(
            row=8,
            column=0,
            columnspan=2,
            sticky="w",
            padx=5,
            pady=10
        )

        ttk.Label(
            self.frame_login,
            text="Usuário:"
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=5,
            pady=3
        )

        ttk.Entry(
            self.frame_login,
            textvariable=self.usuario_copernicus,
            width=35
        ).grid(
            row=0,
            column=1,
            sticky="w",
            padx=5,
            pady=3
        )
        
        ttk.Label(
            self.frame_login,
            text="Senha:"
        ).grid(
            row=1,
            column=0,
            sticky="w",
            padx=5,
            pady=3
        )

        self.entry_senha = ttk.Entry(
            self.frame_login,
            textvariable=self.senha_copernicus,
            width=35,
            show="*"
        )
        
        self.entry_senha.grid(
            row=1,
            column=1,
            sticky="w",
            padx=5,
            pady=3
        )
        

        ttk.Checkbutton(
            self.frame_login,
            text="Lembrar usuário",
            variable=self.lembrar_usuario
        ).grid(
            row=2,
            column=0,
            columnspan=2,
            sticky="w",
            padx=5
        )

        ttk.Checkbutton(
            self.frame_login,
            text="Lembrar senha",
            variable=self.lembrar_senha
        ).grid(
            row=3,
            column=0,
            columnspan=2,
            sticky="w",
            padx=5
        )

        ttk.Checkbutton(
            self.frame_login,
            text="Mostrar senha",
            variable=self.mostrar_senha,
            command=self.alternar_senha
        ).grid(
            row=4,
            column=0,
            columnspan=2,
            sticky="w",
            padx=5
        )
        
        ttk.Label(
            self.frame_login,
            text="Status:"
        ).grid(
            row=5,
            column=0,
            sticky="w",
            padx=5,
            pady=8
        )

        ttk.Label(
            self.frame_login,
            textvariable=self.status_login
        ).grid(
            row=5,
            column=1,
            sticky="w"
        )
        
        self.botao_autenticar = ttk.Button(
            self.frame_login,
            text="Autenticar",
            command=self.autenticar_copernicus
        )

        self.botao_autenticar.grid(
            row=6,
            column=0,
            columnspan=2,
            pady=10
        )

        # ------------------------------------------------------
        # Botão principal de pesquisa
        # ------------------------------------------------------

        self.botao_buscar = ttk.Button(
            self.frame_principal,
            text="Buscar imagem Sentinel-2",
            command=self.buscar_imagem
        )

        self.botao_buscar.grid(
            row=10,
            column=0,
            sticky="w",
            padx=5,
            pady=15
        )

        ttk.Label(
            self.frame_principal,
            textvariable=self.status_pesquisa,
            foreground="red"
        ).grid(
            row=10,
            column=1,
            sticky="w",
            padx=10
        )

        # ------------------------------------------------------
        # Painel de resultado
        # ------------------------------------------------------

        self.frame_resultado = ttk.LabelFrame(
            self.frame_principal,
            text="Resultado da pesquisa",
            padding=10
        )

        self.frame_resultado.grid(
            row=11,
            column=0,
            columnspan=1,
            sticky="w",
            padx=5,
            pady=5
        )
 
        # ------------------------------------------------------
        # Painel de preview Sentinel-2
        # ------------------------------------------------------

        self.frame_preview = ttk.LabelFrame(
            self.frame_principal,
            text="Preview Sentinel-2",
            padding=10
        )

        self.frame_preview.grid(
            row=0,
            column=2,
            rowspan=12,
            sticky="n",
            padx=10,
            pady=10
        ) 
 
 
 
 
        # ------------------------------------------------------
        # Informações da pesquisa
        # ------------------------------------------------------


        # ------------------------------------------------------
        # Informações da pesquisa
        # ------------------------------------------------------

        self.dados_resumo = [

            ("Local", self.info_local),

            ("Latitude", self.info_latitude),

            ("Longitude", self.info_longitude),

            ("Área", self.info_area),

            ("Data limite", self.info_data),

            ("Nuvens máximas", self.info_nuvens),

            ("Produto", self.info_produto),

            ("Data da imagem", self.info_data_imagem),

            ("Resolução", self.info_resolucao)

        ]

        # ------------------------------------------------------
        # Área de texto e barra de rolagem
        # ------------------------------------------------------

        self.texto_resumo = tk.Text(
            self.frame_resultado,
            width=42,
            height=12,
            wrap="word",
            font=("TkDefaultFont", 10),
            state="disabled"
        )

        self.texto_resumo.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=5,
            pady=5
        )

        self.scroll_resumo = ttk.Scrollbar(
            self.frame_resultado,
            orient="vertical",
            command=self.texto_resumo.yview
        )

        self.scroll_resumo.grid(
            row=0,
            column=1,
            sticky="ns",
            pady=5
        )

        self.texto_resumo.configure(
            yscrollcommand=self.scroll_resumo.set
        )

        self.frame_resultado.columnconfigure(
            0,
            weight=1
        )

        # ------------------------------------------------------
        # Botão copiar resumo
        # ------------------------------------------------------

        self.botao_copiar_resumo = ttk.Button(
            self.frame_resultado,
            text="COPIAR RESUMO",
            command=self.copiar_resumo
        )

        self.botao_copiar_resumo.grid(
            row=1,
            column=0,
            columnspan=2,
            pady=8
        )

        # ------------------------------------------------------
        # Atualização automática das informações
        # ------------------------------------------------------

        for titulo, variavel in self.dados_resumo:

            variavel.trace_add(
                "write",
                self.atualizar_resumo
            )

        self.atualizar_resumo()



        # ------------------------------------------------------
        # Preview Sentinel-2
        # ------------------------------------------------------

        self.preview_label = ttk.Label(
            self.frame_preview
        )

        self.preview_label.grid(
            row=0,
            column=0,
            pady=10
        )


        # ------------------------------------------------------
        # Coordenadas
        # ------------------------------------------------------

        ttk.Label(
            self.frame_principal,
            text="Coordenadas (Google Maps)"
        ).grid(
            row=1,
            column=0,
            sticky="w",
            padx=5,
            pady=5
        )

        self.entry_coordenadas = ttk.Entry(
            self.frame_principal,
            textvariable=self.coordenadas,
            width=28
        )

        self.entry_coordenadas.grid(
            row=1,
            column=1,
            sticky="w",
            padx=5,
            pady=5
        )

        self.entry_coordenadas.bind(
            "<FocusOut>",
            lambda evento: self.converter_coordenadas()
        )
       


        # ------------------------------------------------------
        # Resultado da conversão
        # ------------------------------------------------------

        ttk.Label(
            self.frame_principal,
            textvariable=self.label_coordenadas_convertidas
        ).grid(
            row=2,
            column=0,
            sticky="w",
            padx=5,
            pady=5
        )


        ttk.Label(
            self.frame_principal,
            textvariable=self.valor_coordenadas_convertidas
        ).grid(
            row=2,
            column=1,
            sticky="w",
            padx=5,
            pady=5
        )



    # ----------------------------------------------------------
    # Atualizar resumo da pesquisa
    # ----------------------------------------------------------

    def atualizar_resumo(self, *args):

        if not hasattr(self, "texto_resumo"):
            return

        linhas = []

        for titulo, variavel in self.dados_resumo:

            linhas.append(
                f"{titulo}: {variavel.get()}"
            )

        resumo = "\n\n".join(linhas)

        self.texto_resumo.configure(
            state="normal"
        )

        self.texto_resumo.delete(
            "1.0",
            "end"
        )

        self.texto_resumo.insert(
            "1.0",
            resumo
        )

        self.texto_resumo.configure(
            state="disabled"
        )


    # ----------------------------------------------------------
    # Copiar resumo para área de transferência
    # ----------------------------------------------------------

    def copiar_resumo(self):

        resumo = self.texto_resumo.get(
            "1.0",
            "end-1c"
        )

        self.janela.clipboard_clear()

        self.janela.clipboard_append(
            resumo
        )

        self.janela.update()

        print("Resumo copiado para a área de transferência.")




    # ----------------------------------------------------------
    # Mostrar ou ocultar senha
    # ----------------------------------------------------------

    def alternar_senha(self):

        if self.mostrar_senha.get():

            self.entry_senha.config(
                show=""
            )

        else:

            self.entry_senha.config(
                show="*"
            )


    # ----------------------------------------------------------
    # Autenticação Copernicus
    # ----------------------------------------------------------

    def autenticar_copernicus(self):

        usuario = self.usuario_copernicus.get()

        senha = self.senha_copernicus.get()

        if not usuario or not senha:

            self.status_login.set(
                "🔴 Informe usuário e senha"
            )

            return


        try:

            resultado = satelite_auth.autenticar(
                usuario,
                senha
            )


            if resultado.get("sucesso"):

                self.status_login.set(
                    "🟢 Autenticado"
                )


                satelite_config.salvar_login(
                    usuario,
                    senha,
                    self.lembrar_usuario.get(),
                    self.lembrar_senha.get()
                )


            else:

                self.status_login.set(
                    "🔴 Falha na autenticação"
                )


        except Exception as erro:

            self.status_login.set(
                "🔴 Erro: " + str(erro)
            )


    # ----------------------------------------------------------
    # FUNÇÃO F006
    # Montar interface completa
    # ----------------------------------------------------------

    def montar_interface(self):

        self.criar_interface()

        self.criar_variaveis()

        self.criar_campos_basicos()


    # ----------------------------------------------------------
    # FUNÇÃO F007
    # Converter coordenadas Google Maps DMS para decimal
    # ----------------------------------------------------------

    # ----------------------------------------------------------
    # FUNÇÃO F007
    # Converter coordenadas Google Maps DMS ou decimal
    # ----------------------------------------------------------

    def converter_coordenadas(self):

        import re


        texto = self.coordenadas.get().strip()


        # ------------------------------------------------------
        # Formato decimal:
        # -23.136139,-45.710639
        # ------------------------------------------------------

        padrao_decimal = (
            r'(-?\d+\.\d+)\s*,\s*(-?\d+\.\d+)'
        )


        resultado_decimal = re.search(
            padrao_decimal,
            texto
        )


        if resultado_decimal:


            latitude = float(
                resultado_decimal.group(1)
            )


            longitude = float(
                resultado_decimal.group(2)
            )


        else:


            # --------------------------------------------------
            # Formato DMS:
            # 23°08'10.1"S 45°42'38.3"W
            # --------------------------------------------------

            padrao_dms = (
                r'(\d+)°(\d+)\'([\d.]+)"([NS])'
                r'\s+'
                r'(\d+)°(\d+)\'([\d.]+)"([EW])'
            )


            resultado = re.search(
                padrao_dms,
                texto
            )


            if not resultado:

                self.valor_coordenadas_convertidas.set(
                    "formato inválido"
                )

                return


            graus_lat = float(
                resultado.group(1)
            )

            minutos_lat = float(
                resultado.group(2)
            )

            segundos_lat = float(
                resultado.group(3)
            )

            direcao_lat = resultado.group(4)


            graus_lon = float(
                resultado.group(5)
            )

            minutos_lon = float(
                resultado.group(6)
            )

            segundos_lon = float(
                resultado.group(7)
            )

            direcao_lon = resultado.group(8)



            latitude = (
                graus_lat +
                minutos_lat / 60 +
                segundos_lat / 3600
            )


            longitude = (
                graus_lon +
                minutos_lon / 60 +
                segundos_lon / 3600
            )


            if direcao_lat == "S":

                latitude *= -1


            if direcao_lon == "W":

                longitude *= -1



        # ------------------------------------------------------
        # Validar coordenadas
        # ------------------------------------------------------

        if latitude < -90 or latitude > 90:

            self.valor_coordenadas_convertidas.set(
                "latitude inválida"
            )

            return


        if longitude < -180 or longitude > 180:

            self.valor_coordenadas_convertidas.set(
                "longitude inválida"
            )

            return



        # ------------------------------------------------------
        # Atualizar interface
        # ------------------------------------------------------

        self.valor_coordenadas_convertidas.set(
            f"{latitude:.6f},{longitude:.6f}"
        )


        self.latitude = latitude

        self.longitude = longitude

    # ----------------------------------------------------------
    # FUNÇÃO F008
    # Validar dados da pesquisa
    # ----------------------------------------------------------

    def buscar_imagem(self):

        erros = []
        
        
        self.status_pesquisa.set("")
        self.janela.update()
        
        # ------------------------------------------------------
        # Validar data mínima Sentinel-2
        # ------------------------------------------------------

        try:

            data_usuario = datetime.strptime(
                self.data_pesquisa.get(),
                "%d/%m/%Y"
            )


            data_minima = datetime.strptime(
                "23/06/2015",
                "%d/%m/%Y"
            )


            if data_usuario < data_minima:

                erros.append(
                    "Sentinel-2 possui imagens somente a partir de 23/06/2015."
                )
                

        except:

            erros.append(
                "Data inválida. Use DD/MM/AAAA."
            )
            
            self.entry_data.focus_set()

        if not self.nome_local.get().strip():

            erros.append(
                "Informe o nome do local"
            )


        if not hasattr(self, "latitude"):

            erros.append(
                "Processe as coordenadas GPS"
            )


        try:

            area = float(
                self.tamanho_area.get()
            )

            if area <= 0:

                erros.append(
                    "Área inválida"
                )

        except:

            erros.append(
                "Área inválida"
            )


        try:

            nuvens = int(
                self.limite_nuvens.get()
            )

            if nuvens < 0 or nuvens > 100:

                erros.append(
                    "Nuvens deve estar entre 0 e 100%"
                )

        except:

            erros.append(
                "Limite de nuvens inválido"
            )


        if erros:

            self.status_pesquisa.set(
                "ERROS:\n\n" +
                "\n".join(erros)
            )
            
            self.entry_data.focus_set()
            
            
            return



        resumo = (

            "Pesquisa preparada:\n\n"

            f"Local:\n"
            f"{self.nome_local.get()}\n\n"

            f"Latitude:\n"
            f"{self.latitude:.6f}\n\n"

            f"Longitude:\n"
            f"{self.longitude:.6f}\n\n"

            f"Área:\n"
            f"{area:.1f} km x {area:.1f} km\n\n"

            f"Data limite:\n"
            f"{self.data_pesquisa.get()}\n\n"

            f"Nuvens máximas:\n"
            f"{nuvens}%"
        )


        self.info_local.set(
            self.nome_local.get()
        )

        self.info_latitude.set(
            f"{self.latitude:.6f}"
        )

        self.info_longitude.set(
            f"{self.longitude:.6f}"
        )

        self.info_area.set(
            f"{area:.1f} x {area:.1f} km"
        )

        self.info_data.set(
            self.data_pesquisa.get()
        )

        self.info_nuvens.set(
            f"{nuvens}%"
        )

        try:

            resultado = satelite_download.baixar_imagem(

                self.latitude,

                self.longitude,

                area,

                nuvens,

                self.data_pesquisa.get()

            )


        except Exception as erro:

            self.status_pesquisa.set(
                "ERRO:\n\n" +
                str(erro)
            )

            return

        imagem = resultado["imagem"]

        propriedades = imagem.get(
            "properties",
            {}
        )


        self.info_produto.set(
            imagem.get(
                "collection",
                "Sentinel-2"
            )
        )

        data_imagem = str(
            propriedades.get(
                "datetime",
                ""
            )
        )[:10]


        try:

            data_imagem = datetime.strptime(
                data_imagem,
                "%Y-%m-%d"
            ).strftime(
                "%d/%m/%Y"
            )

        except:

            pass


        self.info_data_imagem.set(
            data_imagem
        )
        

        self.info_resolucao.set(
            "10 m/pixel"
        )
        
        nuvens_imagem = propriedades.get(
            "eo:cloud_cover",
            0
        )

        self.info_nuvens.set(
            f"{nuvens_imagem}%"
        )        
        # ------------------------------------------------------
        # Gerar preview Sentinel-2
        # ------------------------------------------------------

        try:

            self.preview_imagem = satelite_preview.carregar_preview_recorte(

                resultado["arquivo"],

                self.latitude,

                self.longitude,

                area,

                800,

                self.nome_local.get(),

                data_imagem,

                nuvens_imagem

            )


            self.preview_label.configure(

                image=self.preview_imagem

            )
            
            self.limpar_temporarios()

        except Exception as erro:

            print(
                "Erro ao gerar preview:",
                erro
            )


    # ----------------------------------------------------------
    # Limpar arquivos temporários Sentinel-2
    # ----------------------------------------------------------

    def limpar_temporarios(self):

        pasta = satelite_download.PASTA_IMAGENS


        try:

            for arquivo in os.listdir(pasta):

                caminho = os.path.join(
                    pasta,
                    arquivo
                )


                if arquivo.endswith(".zip") or arquivo.endswith(".SAFE"):

                    if os.path.isdir(caminho):

                        shutil.rmtree(
                            caminho
                        )

                    else:

                        os.remove(
                            caminho
                        )


            print(
                "Arquivos temporários removidos."
            )


        except Exception as erro:

            print(
                "Erro ao limpar temporários:",
                erro
            )

    # ----------------------------------------------------------
    # Limpar arquivos temporários Sentinel-2
    # ----------------------------------------------------------

    def limpar_temporarios(self):

        pasta = satelite_download.PASTA_IMAGENS


        try:

            for arquivo in os.listdir(pasta):

                caminho = os.path.join(
                    pasta,
                    arquivo
                )


                if arquivo.endswith(".zip") or arquivo.endswith(".SAFE"):

                    if os.path.isdir(caminho):

                        shutil.rmtree(
                            caminho
                        )

                    else:

                        os.remove(
                            caminho
                        )


            print(
                "Arquivos temporários removidos."
            )


        except Exception as erro:

            print(
                "Erro ao limpar temporários:",
                erro
            )

    # ----------------------------------------------------------
    # Carregar configurações salvas
    # ----------------------------------------------------------

    def carregar_configuracoes(self):

        dados = satelite_config.carregar_login()


        self.usuario_copernicus.set(
            dados.get("usuario", "")
        )


        self.senha_copernicus.set(
            dados.get("senha", "")
        )


        self.lembrar_usuario.set(
            dados.get(
                "lembrar_usuario",
                True
            )
        )


        self.lembrar_senha.set(
            dados.get(
                "lembrar_senha",
                True
            )
        )

# ==========================================================
# MAIN
# ==========================================================

def main():

    janela = tk.Tk()

    app = SateliteApp(janela)

    janela.mainloop()

# ==========================================================
# EXECUÇÃO
# ==========================================================

if __name__ == "__main__":

    main()

# FIM DO PROGRAMA

