 

import json
import pandas as pd
from collections import defaultdict
from pathlib import Path
import argparse
from typing import Optional, Dict, List, Any

def analisar_colunas_de_jsons(diretorio: Path) -> Optional[pd.DataFrame]:
    """
    Lê múltiplos arquivos JSON, extrai os nomes das colunas e conta a frequência de nomes repetidos.
    """
    # Dicionário para armazenar a contagem de colunas
    # A chave será o nome da coluna e o valor será uma lista de tuplas (banco, tabela)
    contagem_colunas: Dict[str, List[Dict[str, str]]] = defaultdict(list)

    # Encontra todos os arquivos JSON no diretório especificado
    caminhos_dos_arquivos = list(diretorio.glob('*.json'))
    
    print(f"Encontrando arquivos JSON em '{diretorio}'...")
    
    for caminho in caminhos_dos_arquivos:
        print(f"Processando arquivo: {caminho}")

        try:
            with caminho.open('r', encoding='utf-8') as f:
                lista_de_objetos = json.load(f)

            # O arquivo JSON é uma lista de objetos. Iteramos sobre eles.
            if not isinstance(lista_de_objetos, list):
                print(f"Aviso: O arquivo '{caminho}' não é um JSON com uma lista na raiz. Pulando.")
                continue

            for item_json in lista_de_objetos:
                # Processamos apenas os objetos do tipo 'table'
                if isinstance(item_json, dict) and item_json.get("type") == "table":
                    # Garante que os campos essenciais da tabela existem
                    if "name" in item_json and "database" in item_json and "data" in item_json:
                        nome_tabela = item_json["name"]
                        nome_banco = item_json["database"]
                        dados_tabela = item_json["data"]
                        
                        # Verifica se a tabela não está vazia para extrair as colunas
                        if dados_tabela:
                            # As chaves do primeiro objeto na lista "data" são os nomes das colunas
                            nomes_colunas = dados_tabela[0].keys()
                            for nome_coluna in nomes_colunas:
                                contagem_colunas[nome_coluna].append({'Banco': nome_banco, 'Tabela': nome_tabela})

        except (FileNotFoundError, json.JSONDecodeError) as e:
            print(f"Erro ao processar o arquivo '{caminho}': {e}")
            continue
    
    # Prepara os dados para o DataFrame do Pandas
    dados_para_df: List[Dict[str, Any]] = []
    for coluna, origens in contagem_colunas.items():
        # A lista de origens pode ter duplicatas, então usamos tuplas para garantir a unicidade
        origens_unicas = sorted(list(set([(o['Banco'], o['Tabela']) for o in origens])))
        linha = {'Coluna': coluna, 'Total': len(origens_unicas)}
        
        # Adiciona uma coluna para cada par (banco, tabela)
        for banco, tabela in origens_unicas:
            coluna_origem = f"{banco}.{tabela}"
            linha[coluna_origem] = 1

        dados_para_df.append(linha)

    if not dados_para_df:
        print("\nNenhum dado válido foi encontrado para análise.")
        return None

    # Cria o DataFrame e preenche valores ausentes com 0
    df = pd.DataFrame(dados_para_df).fillna(0)

    # Reordena as colunas para que 'Coluna' e 'Total' venham primeiro
    colunas_ordenadas = ['Coluna', 'Total'] + [col for col in df.columns if col not in ['Coluna', 'Total']]
    df = df[colunas_ordenadas]

    # Ordena o DataFrame para mostrar as colunas mais repetidas primeiro
    df = df.sort_values(by='Total', ascending=False)
    
    return df

def main():
    """Função principal para executar o script a partir da linha de comando."""
    parser = argparse.ArgumentParser(
        description="Analisa colunas de arquivos JSON em um diretório e gera um mapeamento."
    )
    parser.add_argument(
        "diretorio",
        nargs="?",
        default=".",
        help="O diretório onde os arquivos JSON estão localizados. Padrão: diretório atual."
    )
    args = parser.parse_args()

    df_resultado = analisar_colunas_de_jsons(Path(args.diretorio))

    if df_resultado is not None:
        print("\n--- Mapeamento de Colunas a partir de arquivos JSON ---")
        print(df_resultado.to_string())

        # Salva o resultado em um arquivo CSV para análise
        df_resultado.to_csv('mapeamento_colunas_final.csv', index=False)
        print("\nResultado salvo em 'mapeamento_colunas_final.csv'")

if __name__ == "__main__":
    main()