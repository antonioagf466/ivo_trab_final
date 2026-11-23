from leitor import ler_grafo

ARQUIVO = "estradas.txt"


def escolher_cidade(mensagem, cidades):
    while True:
        escolha = input(mensagem).strip()

        if escolha.isdigit() and 1 <= int(escolha) <= len(cidades):
            return cidades[int(escolha) - 1]

        for cidade in cidades:
            if cidade.lower() == escolha.lower():
                return cidade

        print("Cidade não encontrada, tente novamente.")


def main():
    try:
        grafo = ler_grafo(ARQUIVO)
    except FileNotFoundError:
        print(f"Arquivo '{ARQUIVO}' não encontrado.")
        return

    cidades = grafo.cidades()
    if not cidades:
        print("Nenhuma estrada encontrada no arquivo.")
        return

    print("\n=== ACME-LTDA - Menor caminho entre centros de distribuição ===\n")
    print("Lista de adjacência:")
    grafo.mostrar()

    while True:
        print("\nCidades disponíveis:")
        for i, cidade in enumerate(cidades, start=1):
            print(f"  {i} - {cidade}")

        origem = escolher_cidade("\nCidade de origem (nome ou número): ", cidades)
        destino = escolher_cidade("Cidade de destino (nome ou número): ", cidades)

        distancia_total, caminho = grafo.dijkstra(origem, destino)

        print()
        if distancia_total is None:
            print(f"Não existe caminho de {origem} até {destino}.")
        else:
            print(f"Distância Percorrida: {distancia_total} km")
            print("\nCaminho:")
            print(f"  {caminho[0]}")
            for cidade in caminho[1:]:
                print(f"  - {cidade}")

        if input("\nCalcular outra rota? (s/n): ").strip().lower() != "s":
            print("Encerrando.")
            break


if __name__ == "__main__":
    main()