
#!/bin/bash

clear

# Identifica a pasta onde este script está localizado
PASTA_PROJETO="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Entra na pasta do projeto no Google Drive
cd "$PASTA_PROJETO" || exit

# Usa o ambiente virtual que permanece na pasta local
source "$HOME/satelite/venv/bin/activate"

echo "Python usado:"
which python

echo
echo "VIRTUAL_ENV=$VIRTUAL_ENV"
echo

# Executa a versão do projeto localizada no Google Drive
python satelite.py

deactivate

# cd "$HOME/Imagens/satelite"

exec bash

