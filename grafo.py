import heapq


class Grafo:
    def __init__(self):
        self.adjacencia = {}

    def adicionar_cidade(self, cidade):
        if cidade not in self.adjacencia:
            self.adjacencia[cidade] = []

    def adicionar_estrada(self, origem, destino, distancia):
        self.adicionar_cidade(origem)
        self.adicionar_cidade(destino)
        self.adjacencia[origem].append((destino, distancia))
        self.adjacencia[destino].append((origem, distancia))

    def cidades(self):
        return list(self.adjacencia.keys())

    def mostrar(self):
        for cidade, vizinhos in self.adjacencia.items():
            print(f"  {cidade}: {vizinhos}")

    def dijkstra(self, origem, destino):
        distancias = {cidade: float("inf") for cidade in self.adjacencia}
        anterior = {cidade: None for cidade in self.adjacencia}
        distancias[origem] = 0
        fila = [(0, origem)]
        visitados = set()

        while fila:
            distancia_atual, cidade_atual = heapq.heappop(fila)

            if cidade_atual in visitados:
                continue
            visitados.add(cidade_atual)

            if cidade_atual == destino:
                break

            vizinhos = self.adjacencia.get(cidade_atual, [])
            for vizinho, peso in vizinhos:
                nova_distancia = distancia_atual + peso
                distancia_conhecida = distancias.get(vizinho)
                if nova_distancia < distancia_conhecida:
                    distancias[vizinho] = nova_distancia
                    anterior[vizinho] = cidade_atual
                    heapq.heappush(fila, (nova_distancia, vizinho))

        if distancias[destino] == float("inf"):
            return None, []

        caminho = []
        cidade = destino
        while cidade is not None:
            caminho.append(cidade)
            cidade = anterior[cidade]
        caminho.reverse()

        return distancias[destino], caminho