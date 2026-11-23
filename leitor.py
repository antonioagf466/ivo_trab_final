import re
from grafo import Grafo

PADRAO_SETA = re.compile(r"^(.+?)\s*->\s*(.+?)\s*\(\s*(\d+(?:\.\d+)?)\s*\)$")


def converter_numero(texto):
    numero = float(texto)
    return int(numero) if numero.is_integer() else numero


def ler_grafo(caminho_arquivo):
    grafo = Grafo()

    with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
        for numero_linha, linha in enumerate(arquivo, start=1):
            linha = linha.strip().replace("&gt;", ">")

            if not linha or linha.startswith("#"):
                continue

            if "->" in linha:
                encontrado = PADRAO_SETA.match(linha)
                if not encontrado:
                    print(f"Linha {numero_linha} ignorada (formato inválido): {linha}")
                    continue
                origem, destino, distancia = encontrado.groups()
            else:
                partes = linha.split()
                if len(partes) != 3:
                    print(f"Linha {numero_linha} ignorada (formato inválido): {linha}")
                    continue
                origem, destino, distancia = partes

            try:
                grafo.adicionar_estrada(origem.strip(), destino.strip(), converter_numero(distancia))
            except ValueError:
                print(f"Linha {numero_linha} ignorada (distância inválida): {linha}")

    return grafo