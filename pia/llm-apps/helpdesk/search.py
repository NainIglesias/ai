"""Búsqueda por palabras clave en el centro de ayuda, con BM25."""

import bm25s
import pandas as pd


class KeywordSearch:
    """Ordena los artículos por BM25: las palabras que comparten con la consulta, contando más las raras.

    Las palabras vacías se dejan fuera tanto de los artículos como de la consulta. La lista "en" de bm25s tiene 33
    palabras; "en_plus", la que se usa aquí por defecto, tiene 179, con palabras como "my", "can" y "you", que de
    otro modo colocaban el artículo equivocado en primer lugar en dos de los tickets etiquetados (notebook
    *Encontrar el texto adecuado: búsqueda por palabras clave*). Las listas son por idioma.
    """

    def __init__(self, articles: pd.DataFrame, stopwords: str | list[str] = "en_plus"):
        self.ids = articles["id"].tolist()
        self.stopwords = stopwords
        corpus = (articles["title"] + "\n" + articles["text"]).tolist()
        self.retriever = bm25s.BM25()
        self.retriever.index(bm25s.tokenize(corpus, stopwords=stopwords, show_progress=False), show_progress=False)

    def search(self, query: str, k: int = 3) -> list[tuple[str, float]]:
        """Los k mejores artículos para la consulta, como (id del artículo, puntuación), el mejor primero."""
        query_tokens = bm25s.tokenize(query, stopwords=self.stopwords, show_progress=False)
        positions, scores = self.retriever.retrieve(query_tokens, k=k, show_progress=False)
        return [(self.ids[position], round(float(score), 3)) for position, score in zip(positions[0], scores[0])]
