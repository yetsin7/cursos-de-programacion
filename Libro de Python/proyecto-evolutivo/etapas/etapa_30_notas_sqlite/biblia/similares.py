# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 23 — Machine Learning
# ARCHIVO: biblia/similares.py
# "Versículos parecidos": un recomendador con TF-IDF y similitud del coseno.
# =============================================================================
#
# Instalar:   pip install scikit-learn
#
# El problema: ¿cómo decide un programa que dos textos "se parecen"?
#   1) VECTORIZAR: convertir cada texto en una lista de números.
#      TF-IDF da más peso a las palabras que son frecuentes EN ESE texto (TF) pero
#      RARAS en el resto (IDF). "pastor" pesa mucho; "de" casi nada.
#   2) COMPARAR: medir el ángulo entre dos vectores (similitud del coseno):
#      1.0 = idénticos en contenido · 0.0 = nada en común.
#
# Esto es aprendizaje NO supervisado: no hay "respuestas correctas" de ejemplo;
# el algoritmo encuentra estructura por sí solo.
# =============================================================================

from __future__ import annotations

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from biblia import utilidades as util
from biblia.estadisticas import PALABRAS_VACIAS
from biblia.modelos import Versiculo


class BuscadorSemantico:
    """Entrena una vez con una lista de versículos y luego responde consultas."""

    def __init__(self, versiculos: list[Versiculo]) -> None:
        if len(versiculos) < 2:
            raise ValueError("Se necesitan al menos 2 versículos.")
        self.versiculos = versiculos
        self._indice = {v.clave: i for i, v in enumerate(versiculos)}
        self._vectorizador = TfidfVectorizer(
            preprocessor=util.normalizar,                 # minúsculas y sin acentos (nuestra función)
            stop_words=sorted(util.normalizar(p) for p in PALABRAS_VACIAS),   # ignora palabras vacías
            ngram_range=(1, 2),                           # palabras sueltas y pares: "vida eterna"
            sublinear_tf=True,                            # amortigua palabras muy repetidas
        )
        # fit_transform APRENDE el vocabulario y devuelve la matriz (versículos × palabras).
        self._matriz = self._vectorizador.fit_transform(v.texto for v in versiculos)

    def parecidos_a(self, versiculo: Versiculo, cuantos: int = 5) -> list[tuple[Versiculo, float]]:
        """Los versículos más parecidos a uno que ya está en el índice."""
        posicion = self._indice[versiculo.clave]
        puntajes = cosine_similarity(self._matriz[posicion], self._matriz).ravel()
        puntajes[posicion] = -1                           # excluirse a sí mismo
        return self._mejores(puntajes, cuantos)

    def buscar_por_significado(self, frase: str, cuantos: int = 5) -> list[tuple[Versiculo, float]]:
        """Busca con una FRASE libre ("Dios cuida de mí"), sin exigir palabras exactas."""
        vector = self._vectorizador.transform([frase])    # transform: usa el vocabulario YA aprendido
        puntajes = cosine_similarity(vector, self._matriz).ravel()
        return self._mejores(puntajes, cuantos)

    def _mejores(self, puntajes, cuantos: int) -> list[tuple[Versiculo, float]]:
        # argsort ordena de menor a mayor → invertimos [::-1] y tomamos los primeros.
        orden = puntajes.argsort()[::-1][:cuantos]
        return [(self.versiculos[i], float(puntajes[i])) for i in orden if puntajes[i] > 0]
