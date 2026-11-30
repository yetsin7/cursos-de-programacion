# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 13 — Entorno virtual y pip
# ARCHIVO: modelos.py
# Las CLASES que representan el mundo bíblico: Versiculo y Biblia.
# =============================================================================
#
# Una CLASE es un molde; un OBJETO es una pieza hecha con ese molde.
#   class Versiculo  → el molde          Versiculo("Juan", 3, 16, "...") → un objeto
# Un objeto junta DATOS (atributos) y COMPORTAMIENTO (métodos).
# =============================================================================

from biblia.errores import VersiculoNoEncontrado
from biblia import utilidades as util


class Versiculo:
    """Un versículo: dónde está (libro, capítulo, número) y qué dice."""

    def __init__(self, libro, capitulo, numero, texto):
        # __init__ es el CONSTRUCTOR: se ejecuta al crear el objeto.
        # "self" es el objeto mismo; self.libro guarda el dato DENTRO del objeto.
        self.libro = libro
        self.capitulo = capitulo
        self.numero = numero
        self.texto = texto

    @property
    def referencia(self):
        """Una PROPERTY se usa como atributo (v.referencia) pero se calcula al pedirla."""
        return util.formatear_referencia(self.libro, self.capitulo, self.numero)

    def contiene(self, palabra):
        """¿Aparece la palabra en el texto (ignorando mayúsculas y acentos)?"""
        return util.normalizar(palabra) in util.normalizar(self.texto)

    # --- Métodos "mágicos" (dunder): le enseñan a Python cómo tratar al objeto ---
    def __str__(self):
        """Lo que muestra print(objeto): pensado para personas."""
        return f"{self.referencia}\n{self.texto}"

    def __repr__(self):
        """Lo que se ve al depurar: pensado para programadores."""
        return f"Versiculo({self.libro!r}, {self.capitulo}, {self.numero}, ...)"

    def __eq__(self, otro):
        """Dos versículos son iguales si tienen la misma ubicación."""
        return isinstance(otro, Versiculo) and self.clave == otro.clave

    def __hash__(self):
        """Necesario para poder usar versículos dentro de sets y como claves de dict."""
        return hash(self.clave)

    @property
    def clave(self):
        return (self.libro, self.capitulo, self.numero)


class Biblia:
    """La colección de todos los versículos. Sabe buscar y listar."""

    def __init__(self, datos):
        # `datos` es el diccionario anidado de datos_muestra.py.
        # El guion bajo inicial (_versiculos) es una CONVENCIÓN: "uso interno,
        # no lo toques desde afuera". Eso se llama ENCAPSULAMIENTO.
        self._versiculos = {}
        for libro, capitulos in datos.items():
            for capitulo, versiculos in capitulos.items():
                for numero, texto in versiculos.items():
                    v = Versiculo(libro, capitulo, numero, texto)
                    self._versiculos[v.clave] = v

    # Métodos mágicos de "colección": la Biblia se comporta como una lista.
    def __len__(self):
        return len(self._versiculos)          # len(biblia) funciona

    def __iter__(self):
        return iter(self._versiculos.values())  # for v in biblia: funciona

    def obtener(self, libro, capitulo, numero):
        try:
            return self._versiculos[(libro, capitulo, numero)]
        except KeyError:
            raise VersiculoNoEncontrado(
                f"{libro} {capitulo}:{numero} no está en la mini-Biblia."
            ) from None

    def capitulo(self, libro, capitulo):
        """Lista de versículos de un capítulo (en orden)."""
        resultado = [v for v in self if v.libro == libro and v.capitulo == capitulo]
        if not resultado:
            raise VersiculoNoEncontrado(f"{libro} {capitulo} no está en la mini-Biblia.")
        return sorted(resultado, key=lambda v: v.numero)

    def libros(self):
        """Nombres de libros sin repetir y en el orden en que aparecen."""
        return list(dict.fromkeys(v.libro for v in self))

    def buscar(self, palabra):
        # >>> NUEVO: lista por COMPRENSIÓN — la forma compacta de "recorrer, filtrar y juntar".
        return [v for v in self if v.contiene(palabra)]

    def buscar_perezoso(self, palabra):
        """Igual que buscar(), pero es un GENERADOR: entrega un resultado a la vez.

        `yield` pausa la función y entrega un valor; al pedir el siguiente, continúa
        justo donde quedó. Así no se arma toda la lista en memoria: útil con
        31,103 versículos si solo quieres los primeros.
        """
        for v in self:
            if v.contiene(palabra):
                yield v

    def versiculos_de(self, libro):
        """Generador de los versículos de un libro."""
        return (v for v in self if v.libro == libro)      # expresión generadora
