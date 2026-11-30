# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 13 — Entorno virtual y pip
# ARCHIVO: marcadores.py
# HERENCIA y POLIMORFISMO: favoritos y notas son tipos de 'marcador'.
# =============================================================================
#
#   Marcador           ← clase PADRE: lo que comparten todos los marcadores
#    ├── Favorito      ← clase HIJA: un marcador simple ★
#    └── Nota          ← clase HIJA: un marcador con texto personal ✎
#
# POLIMORFISMO: se llama igual (`descripcion()`) a cualquier marcador y cada
# tipo responde a su manera, sin que quien llama tenga que saber cuál es.
# =============================================================================


class Marcador:
    """Base: un marcador apunta a un versículo."""

    def __init__(self, versiculo):
        self.versiculo = versiculo

    def descripcion(self):
        # Las clases hijas SOBRESCRIBEN este método (override).
        return self.versiculo.referencia

    # >>> NUEVO: convertir el objeto en un dict simple, que SÍ se puede guardar en JSON.
    def a_dict(self):
        return {
            "tipo": type(self).__name__,          # "Favorito" o "Nota"
            "libro": self.versiculo.libro,
            "capitulo": self.versiculo.capitulo,
            "numero": self.versiculo.numero,
        }

    def __eq__(self, otro):
        """Dos marcadores son iguales si son del MISMO tipo y del mismo versículo.

        Sin esto, Python compararía por identidad (¿son el mismo objeto en
        memoria?) y permitiría guardar el mismo favorito muchas veces.
        """
        return type(self) is type(otro) and self.versiculo == otro.versiculo

    def __hash__(self):
        return hash((type(self).__name__, self.versiculo))


class Favorito(Marcador):
    """Un versículo favorito."""

    def descripcion(self):
        # super() llama a la versión del PADRE y la extendemos.
        return f"★ {super().descripcion()}"


class Nota(Marcador):
    """Un versículo con una nota personal."""

    def __init__(self, versiculo, texto_nota):
        super().__init__(versiculo)          # el padre guarda el versículo
        self.texto_nota = texto_nota         # la hija agrega su dato propio

    def descripcion(self):
        return f"✎ {super().descripcion()} — «{self.texto_nota}»"

    def a_dict(self):
        datos = super().a_dict()                 # lo del padre...
        datos["nota"] = self.texto_nota          # ...más lo propio de Nota
        return datos


class ColeccionMarcadores:
    """Guarda marcadores. El acceso a la lista interna está ENCAPSULADO."""

    def __init__(self):
        self.__marcadores = []               # doble guion bajo: "privado" (name mangling)

    def agregar(self, marcador):
        if marcador in self.__marcadores:
            return False
        self.__marcadores.append(marcador)
        return True

    def __len__(self):
        return len(self.__marcadores)

    def __iter__(self):
        return iter(list(self.__marcadores))  # copia: nadie modifica la lista original

    def __contains__(self, versiculo):
        return any(m.versiculo == versiculo for m in self.__marcadores)

    def tiene_favorito(self, versiculo):
        return any(isinstance(m, Favorito) and m.versiculo == versiculo for m in self.__marcadores)
