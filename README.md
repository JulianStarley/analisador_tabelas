# Guia de Uso: Analisador de Colunas JSON

Este script em Python analisa um diretório de arquivos JSON, extrai os nomes das tabelas e suas colunas, e gera um relatório em formato CSV (`mapeamento_colunas_final.csv`). O relatório mostra a frequência e a origem de cada nome de coluna, ajudando a identificar padrões e duplicatas em múltiplos bancos de dados.

## Pré-requisitos

- **Python 3.6 ou superior** instalado.
- **pip** (gerenciador de pacotes do Python), que geralmente já vem com o Python.

## 1. Configuração do Ambiente

Para manter as dependências do projeto isoladas, é altamente recomendado usar um ambiente virtual.

## 2. Crie o ambiente (só precisa ser feito uma vez)

python -m venv venv

## 3. Ative o ambiente (deve ser feito toda vez que abrir um novo terminal)

## 3.a. No Windows

.\venv\Scripts\activate

## 3.b. No macOS ou Linux

source venv/bin/activate

### a. Navegue até a pasta do projeto

Abra seu terminal (Prompt de Comando, PowerShell, etc.) e use o comando `cd` para ir até o diretório onde o script `analisador_colunas.py` está salvo.

cd "seu caminho especificado"

Para execução do arquivos em formato JSON é recomendável utiliza-los dentro da mesma pasta em que a varredura será feita, do contrário o parametro do caminho terá que ser ajustado via codigo.

### Resultados da Análise

Relatório no Terminal: Uma tabela será exibida diretamente no terminal, mostrando o nome de cada coluna, a quantidade de vezes que ela se repete e em quais bancos de dados/tabelas ela foi encontrada.

### b. Passos pós-execução

Um arquivo chamado "mapeamento_colunas_final.csv" será criado na mesma pasta. Voce deve abrir um novo arquivo em excel e importar o csv usando as virgulas como separadores, caso use o power query ele pode tentar converter os valores como 1.0 para 10, corrija isso selecionando todas as colunas que apresentam o problema altere seu formato para texto, depois subtitua o "." por "," e em seguida altere o formato para decimal, assim a consistencia dos dados será garantida.
