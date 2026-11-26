# SATELITE.PY — Satellite Imagery Monitoring System

## 1. Overview

SATELITE.PY is a Python-based application under development for searching, downloading, processing, and analyzing satellite imagery for territorial monitoring and environmental observation.

The project aims to provide accessible geospatial tools for observing changes in urban areas, rural properties, vegetation, infrastructure, and land use.

### **The long-term vision is to evolve into an Automated AI Geospatial Monitoring System, capable of periodically revisiting selected areas, comparing recent satellite imagery with previous acquisitions, detecting changes, and generating alerts.**

## 2. Current Development Status

SATELITE.PY is currently in its initial development stage.

The implemented and tested functionality focuses on searching, downloading, and generating geographic previews of Sentinel-2 satellite imagery.

The application provides a graphical interface built with Python and Tkinter, allowing users to define geographic coordinates, search parameters, and image selection criteria.

Advanced image analysis, automatic monitoring, artificial intelligence detection, and notification systems are planned for future development and are not yet implemented.

## 3. Data Sources

The initial development uses Sentinel-2 imagery from the European Space Agency (ESA), available through the Copernicus Data Space Ecosystem.

Sentinel-2 provides multispectral imagery with spatial resolutions of up to 10 meters, suitable for several environmental and territorial monitoring applications.

A future objective is to integrate higher-resolution commercial imagery, particularly Pléiades Neo from Airbus, with spatial resolution of approximately 30 centimeters.

Additional satellite data providers may be integrated as the project evolves, depending on technical feasibility, access conditions, and licensing requirements.

## 4. Main Features

Currently implemented features:

- Search satellite imagery using geographic coordinates.
- Define an area of interest and its geographic extent.
- Filter available images by acquisition date and cloud coverage.
- Authenticate with the Copernicus Data Space Ecosystem.
- Download selected Sentinel-2 satellite imagery.
- Extract image data and perform geographic cropping.
- Generate RGB image previews.
- Save generated previews in PNG format.
- Manage temporary files created during the download and processing workflow.

## 5. Project Architecture

The application follows a modular architecture, separating the graphical interface, authentication, configuration, data search, downloading, image processing, and preview generation.

The main modules are designed to support future expansion and integration of additional satellite providers and image analysis tools.

### 5.1. Current Operational Workflow

1. Enter the location name.
2. Enter or paste geographic coordinates obtained from Google Maps.
3. Convert coordinates from DMS format to decimal latitude and longitude when necessary.
4. Define the area of interest, date range, and maximum cloud coverage.
5. Authenticate with the Copernicus Data Space Ecosystem.
6. Search for available satellite scenes and select a suitable image.
7. Download the selected satellite product.
8. Extract image data, perform geographic cropping, and generate an RGB preview.
9. Save the generated preview locally.
10. Remove temporary files after processing.

### 5.2. Processing Architecture

The current Sentinel-2 processing workflow can be summarized as follows:

```text
Google Maps (GPS Coordinates)
          |
          v
Coordinate Conversion (DMS to Decimal)
          |
          v
Copernicus STAC Search
          |
          v
Sentinel-2 Product Download
          |
          v
TCI Image Extraction
          |
          v
Geographic Cropping
          |
          v
RGB Preview Generation
          |
          v
PNG File Export
          |
          v
Temporary File Cleanup
```

## 6. Project Structure

The project is organized into independent Python modules, configuration files, and supporting directories.

```text
satelite/
├── imagens/
├── cache/
├── json/
├── logs/
├── testes/
├── satelite.py
├── satelite_download.py
├── satelite_preview.py
├── satelite_auth.py
├── satelite_config.py
├── satelite.sh
└── requirements.txt
```

Local virtual environments, downloaded satellite products, credentials, and temporary files should not be included in the public GitHub repository.

## 7. Installation

Create a Python virtual environment and install the project dependencies.

```bash
cd ~/satelite
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## 8. Execution

The application can be started using the simplified launcher command:

```bash
satelite
```

Alternatively, run the launcher script directly:

```bash
~/satelite/satelite.sh
```

## 9. Image Naming Convention

Generated previews use descriptive filenames containing the location, acquisition date, area size, cloud coverage, and geographic coordinates.

Example:

```text
Zilah26_20-07-2026_3km_20nuv_-23.136139_-45.710639.png
```

## 10. Temporal Image Comparison

Satellite images acquired on different dates can be used to observe geographic changes over time.

The following example illustrates the potential of temporal comparison using two reference images of the same area:

- `terras_do_vale_em_2015_e 2025.png`
![Comparison of the Paraíba Valley in 2015 and 2025](imagens/terras_do_vale_em_2015_e%202025.png)

A side-by-side comparison highlights the expansion of a gated community in the Paraíba Valley, São Paulo, Brazil, over a ten-year period.

Automated temporal comparison and change detection are planned features and are not yet part of the current implementation.

## 11. Long-Term Vision: Automated AI Geospatial Monitoring

The long-term goal is to transform SATELITE.PY into an automated geospatial monitoring platform supported by artificial intelligence and computer vision.

The system is intended to periodically revisit configured areas, retrieve new satellite imagery, and compare it with previously acquired images.

AI models such as YOLO, or other suitable computer vision models, may be integrated to identify objects, classify features, and detect relevant changes.

The monitoring process is expected to support configurable detection models and application-specific parameters.

When relevant changes are detected, the system is intended to generate visual alerts in the graphical interface and notifications through Telegram.

## 12. Planned Monitoring Applications

Potential applications include:

- **Deforestation:** identifying vegetation removal and changes in forest cover.
- **Land invasion and encroachment:** monitoring unauthorized occupation or expansion into restricted areas.
- **Tents and temporary structures:** identifying the appearance or removal of temporary installations.
- **Vehicles:** detecting cars, trucks, and other visible vehicles when image resolution permits.
- **Wildfires:** identifying fire events and changes associated with burned areas.
- **Construction and demolition:** monitoring new buildings, construction progress, and removal of existing structures.
- **Flooding:** identifying flooded areas and changes in water coverage.
- **Drought:** monitoring vegetation stress and changes associated with dry conditions.
- **Erosion:** observing changes in soil and terrain.
- **Improper land use:** identifying potential changes or activities inconsistent with the intended use of an area.

These applications will depend on image resolution, acquisition frequency, environmental conditions, and the capabilities of the selected detection models.

## 13. Development Roadmap

Planned improvements include:

- Automated comparison between images acquired on different dates.
- Spectral indices such as NDVI for vegetation analysis.
- Geospatial report generation and export.
- Periodic revisits and automated image acquisition.
- AI-assisted object detection and change analysis.
- Configurable monitoring profiles for different applications.
- Visual alerts and Telegram notifications.
- Integration with additional satellite imagery providers, including higher-resolution sources.

## 14. License and Data Usage

The project prioritizes publicly accessible satellite imagery and open geospatial data sources whenever possible.

Each data provider's licensing terms, usage restrictions, and attribution requirements must be respected.

Commercial imagery and services, including Pléiades Neo, may require specific licenses, subscriptions, or payment.

## 15. Project Status

SATELITE.PY is an evolving project in its early development stage, with its current focus on building a reliable foundation for satellite imagery acquisition and geographic visualization.

Contributions, suggestions, and collaboration are welcome as the project progresses.

---

# SATELITE.PY — Sistema de Monitoramento por Imagens de Satélite

## 1. Visão geral

O SATELITE.PY é um aplicativo desenvolvido em Python, em fase inicial de desenvolvimento, destinado à pesquisa, ao download, ao processamento e à análise de imagens de satélite para monitoramento territorial e observação ambiental.

O projeto tem como objetivo disponibilizar ferramentas geoespaciais acessíveis para observar mudanças em áreas urbanas, propriedades rurais, vegetação, infraestrutura e uso do solo.

### **A visão de longo prazo é evoluir para um Sistema Automatizado de Monitoramento Geoespacial com Inteligência Artificial, capaz de revisitar periodicamente áreas selecionadas, comparar imagens recentes de satélite com aquisições anteriores, detectar mudanças e gerar alertas.**

## 2. Estágio atual do desenvolvimento

O SATELITE.PY encontra-se atualmente em seu estágio inicial de desenvolvimento.

As funcionalidades implementadas e testadas concentram-se na pesquisa, no download e na geração de previews geográficos de imagens do satélite Sentinel-2.

O aplicativo oferece uma interface gráfica desenvolvida em Python e Tkinter, permitindo definir coordenadas geográficas, parâmetros de pesquisa e critérios de seleção de imagens.

A análise avançada de imagens, o monitoramento automático, a detecção por inteligência artificial e os sistemas de notificação estão previstos para etapas futuras e ainda não foram implementados.

## 3. Fontes de dados

O desenvolvimento inicial utiliza imagens Sentinel-2 da Agência Espacial Europeia (ESA), disponibilizadas por meio do Copernicus Data Space Ecosystem.

O Sentinel-2 oferece imagens multiespectrais com resolução espacial de até 10 metros, adequadas para diversas aplicações de monitoramento ambiental e territorial.

Um objetivo futuro é integrar imagens comerciais de maior resolução, especialmente o Pléiades Neo da Airbus, com resolução espacial de aproximadamente 30 centímetros.

Outros provedores de dados de satélite poderão ser integrados conforme a evolução do projeto, considerando a viabilidade técnica, as condições de acesso e os requisitos de licenciamento.

## 4. Principais funcionalidades

Funcionalidades atualmente implementadas:

- Pesquisar imagens de satélite utilizando coordenadas geográficas.
- Definir uma área de interesse e sua extensão geográfica.
- Filtrar imagens disponíveis por data de aquisição e cobertura de nuvens.
- Autenticar-se no Copernicus Data Space Ecosystem.
- Baixar imagens de satélite Sentinel-2 selecionadas.
- Extrair os dados das imagens e realizar recortes geográficos.
- Gerar previews de imagens em RGB.
- Salvar os previews gerados no formato PNG.
- Gerenciar arquivos temporários criados durante o fluxo de download e processamento.

## 5. Arquitetura do projeto

O aplicativo segue uma arquitetura modular, separando a interface gráfica, autenticação, configuração, pesquisa de dados, download, processamento de imagens e geração de previews.

Os módulos principais são projetados para permitir futuras expansões e a integração de provedores adicionais de imagens de satélite e ferramentas de análise.

### 5.1. Fluxo operacional atual

1. Informar o nome do local.
2. Informar ou colar as coordenadas geográficas obtidas no Google Maps.
3. Converter as coordenadas do formato DMS para latitude e longitude decimais, quando necessário.
4. Definir a área de interesse, o período de datas e o limite máximo de cobertura de nuvens.
5. Autenticar-se no Copernicus Data Space Ecosystem.
6. Pesquisar cenas de satélite disponíveis e selecionar uma imagem adequada.
7. Baixar o produto de satélite selecionado.
8. Extrair os dados da imagem, realizar o recorte geográfico e gerar um preview RGB.
9. Salvar localmente o preview gerado.
10. Remover os arquivos temporários após o processamento.

### 5.2. Arquitetura de processamento

O fluxo atual de processamento Sentinel-2 pode ser resumido da seguinte forma:

```text
Google Maps (Coordenadas GPS)
          |
          v
Conversão de Coordenadas (DMS para Decimal)
          |
          v
Pesquisa STAC Copernicus
          |
          v
Download do Produto Sentinel-2
          |
          v
Extração da Imagem TCI
          |
          v
Recorte Geográfico
          |
          v
Geração do Preview RGB
          |
          v
Exportação do Arquivo PNG
          |
          v
Limpeza dos Arquivos Temporários
```

## 6. Estrutura do projeto

O projeto é organizado em módulos Python independentes, arquivos de configuração e diretórios auxiliares.

```text
satelite/
├── imagens/
├── cache/
├── json/
├── logs/
├── testes/
├── satelite.py
├── satelite_download.py
├── satelite_preview.py
├── satelite_auth.py
├── satelite_config.py
├── satelite.sh
└── requirements.txt
```

Ambientes virtuais locais, produtos de satélite baixados, credenciais e arquivos temporários não devem ser incluídos no repositório público do GitHub.

## 7. Instalação

Crie um ambiente virtual Python e instale as dependências do projeto.

```bash
cd ~/satelite
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## 8. Execução

O aplicativo pode ser iniciado utilizando o comando simplificado:

```bash
satelite
```

Como alternativa, execute diretamente o script de inicialização:

```bash
~/satelite/satelite.sh
```

## 9. Convenção de nomes dos arquivos

Os previews gerados utilizam nomes descritivos contendo o local, a data de aquisição, o tamanho da área, a cobertura de nuvens e as coordenadas geográficas.

Exemplo:

```text
Zilah26_20-07-2026_3km_20nuv_-23.136139_-45.710639.png
```

## 10. Comparação temporal de imagens

Imagens de satélite obtidas em diferentes datas podem ser utilizadas para observar mudanças geográficas ao longo do tempo.

O exemplo a seguir ilustra o potencial da comparação temporal utilizando duas imagens de referência da mesma área:

- `terras_do_vale_em_2015_e 2025.png`

Uma comparação lado a lado evidencia a expansão em um condomínio fechado no Vale do Paraíba, SP, Brazil.

A comparação temporal automatizada e a detecção de mudanças são funcionalidades planejadas e ainda não fazem parte da implementação atual.

## 11. Visão de longo prazo: Monitoramento geoespacial automatizado com IA

O objetivo de longo prazo é transformar o SATELITE.PY em uma plataforma automatizada de monitoramento geoespacial, apoiada por inteligência artificial e visão computacional.

O sistema deverá revisitar periodicamente áreas configuradas, obter novas imagens de satélite e compará-las com imagens adquiridas anteriormente.

Modelos de inteligência artificial como YOLO, ou outros modelos adequados de visão computacional, poderão ser integrados para identificar objetos, classificar elementos e detectar mudanças relevantes.

Espera-se que o processo de monitoramento ofereça modelos de detecção configuráveis e parâmetros específicos para cada aplicação.

Quando mudanças relevantes forem detectadas, o sistema deverá gerar alertas visuais na interface gráfica e notificações por meio do Telegram.

## 12. Aplicações de monitoramento planejadas

As aplicações potenciais incluem:

- **Desmatamento:** identificar a remoção de vegetação e alterações na cobertura florestal.
- **Invasão e ocupação irregular de terras:** monitorar ocupações não autorizadas ou avanços sobre áreas restritas.
- **Barracas e estruturas temporárias:** identificar o surgimento ou a remoção de instalações temporárias.
- **Veículos:** detectar carros, caminhões e outros veículos visíveis quando a resolução da imagem permitir.
- **Incêndios florestais:** identificar ocorrências de fogo e alterações associadas a áreas queimadas.
- **Construção e demolição:** monitorar novas edificações, o avanço de obras e a remoção de estruturas existentes.
- **Enchentes e inundações:** identificar áreas alagadas e alterações na cobertura de água.
- **Secas:** monitorar o estresse da vegetação e alterações associadas a condições de estiagem.
- **Erosão:** observar alterações no solo e no terreno.
- **Uso inadequado do solo:** identificar possíveis alterações ou atividades incompatíveis com a utilização prevista de uma área.

Essas aplicações dependerão da resolução das imagens, da frequência de aquisição, das condições ambientais e das capacidades dos modelos de detecção selecionados.

## 13. Etapas futuras do desenvolvimento

As melhorias planejadas incluem:

- Comparação automatizada entre imagens obtidas em diferentes datas.
- Índices espectrais, como NDVI, para análise da vegetação.
- Geração e exportação de relatórios geoespaciais.
- Revisitas periódicas e aquisição automatizada de imagens.
- Detecção de objetos e análise de mudanças com auxílio de inteligência artificial.
- Perfis de monitoramento configuráveis para diferentes aplicações.
- Alertas visuais e notificações pelo Telegram.
- Integração com outros provedores de imagens de satélite, incluindo fontes de maior resolução.

## 14. Licença e utilização dos dados

O projeto prioriza imagens de satélite de acesso público e fontes abertas de dados geoespaciais sempre que possível.

As condições de licenciamento, restrições de uso e exigências de atribuição de cada provedor de dados devem ser respeitadas.

Imagens e serviços comerciais, incluindo o Pléiades Neo, poderão exigir licenças específicas, assinaturas ou pagamento.

## 15. Situação do projeto

O SATELITE.PY é um projeto em evolução e em estágio inicial de desenvolvimento, atualmente concentrado na construção de uma base confiável para aquisição de imagens de satélite e visualização geográfica.

Contribuições, sugestões e colaborações são bem-vindas à medida que o projeto evolui.
