import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        self.G.clear()
        stazioni = DAO.get_stazioni()
        dizionario_id = {}
        for s in stazioni:
            dizionario_id[s.id] = s
        tratte = DAO.get_tratte_filtrate_anno(year)
        for (id1, id2) in tratte:
            if id1 in dizionario_id.keys() and id2 in dizionario_id.keys():
                self.G.add_edge(dizionario_id[id1], dizionario_id[id2])

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO
        return list(self.G.nodes())

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO
        return self.G.degree(node)

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_recursive(start)

        return b

        # TODO



    def get_reachable_bfs_tree(self, start):
        tree = nx.bfs_tree(self.G, start)
        nodes = list(tree.nodes)
        nodes.remove(start)
        return nodes

    def get_reachable_recursive(self, start):
        visitati = []
        self.ricorsione(start, visitati)
        visitati.remove(start)
        return visitati


    def ricorsione(self,nodo_corrente, visitati):
        visitati.append(nodo_corrente)
        for n in self.G.neighbors(nodo_corrente):
            if n not in visitati:
                self.ricorsione(n, visitati)


