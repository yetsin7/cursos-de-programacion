# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 21 — FastAPI
# ARCHIVO: api_fastapi/app.py
# La API de la Biblia con FastAPI: validación, documentación y CRUD de marcadores.
# =============================================================================
#
# Instalar:   pip install fastapi uvicorn          (para pruebas: httpx)
# Ejecutar (desde la carpeta de la etapa):
#       uvicorn api_fastapi.app:app --reload --port 8002
# Documentación interactiva GRATIS:   http://127.0.0.1:8002/docs
#
# Compara con la Etapa 19: allí escribimos el enrutado, el JSON y los códigos de
# estado a mano. FastAPI lo hace a partir de nuestras funciones y TYPE HINTS.
# =============================================================================

from __future__ import annotations

from pathlib import Path
from typing import Annotated, Literal

from fastapi import Depends, FastAPI, HTTPException, Query, status
from pydantic import BaseModel, Field

from biblia import almacenamiento, consulta
from biblia.errores import BibliaError, VersiculoNoEncontrado
from biblia.marcadores import ColeccionMarcadores, Favorito, Nota
from biblia.modelos import FuenteBiblia, Versiculo

app = FastAPI(title="Mi Biblia en Python", version="0.21.0",
              description="API de lectura bíblica que se construye paso a paso.")


# --- 1. MODELOS PYDANTIC: describen y VALIDAN los datos --------------------------------
class VersiculoOut(BaseModel):
    """Forma de la RESPUESTA. FastAPI la usa para filtrar y para documentar."""
    libro: str
    capitulo: int
    numero: int
    referencia: str
    texto: str

    @classmethod
    def desde(cls, v: Versiculo) -> VersiculoOut:
        return cls(libro=v.libro, capitulo=v.capitulo, numero=v.numero, referencia=v.referencia, texto=v.texto)


class MarcadorIn(BaseModel):
    """Forma del CUERPO que envía el cliente al crear un marcador."""
    libro: str = Field(min_length=1, examples=["Juan"])
    capitulo: int = Field(ge=1, examples=[3])           # ge=1 → "greater or equal": mínimo 1
    numero: int = Field(ge=1, examples=[16])
    tipo: Literal["favorito", "nota"] = "favorito"      # solo se aceptan estos dos valores
    nota: str | None = Field(default=None, max_length=300)


class MarcadorOut(BaseModel):
    tipo: str
    referencia: str
    nota: str | None = None


# --- 2. DEPENDENCIAS: cosas que las rutas necesitan, entregadas por FastAPI -----------
def obtener_biblia() -> FuenteBiblia:
    return consulta.biblia


ARCHIVO_API = almacenamiento.CARPETA_DATOS / "marcadores_api.json"


def obtener_ruta_marcadores() -> Path:
    return ARCHIVO_API


BibliaDep = Annotated[FuenteBiblia, Depends(obtener_biblia)]
RutaDep = Annotated[Path, Depends(obtener_ruta_marcadores)]


# --- 3. RUTAS (lectura) ---------------------------------------------------------------
@app.get("/libros", response_model=list[str], tags=["Lectura"])
def listar_libros(biblia: BibliaDep):
    return biblia.libros()


@app.get("/versiculos/{libro}/{capitulo}/{numero}", response_model=VersiculoOut, tags=["Lectura"])
def ver_versiculo(libro: str, capitulo: int, numero: int, biblia: BibliaDep):
    # capitulo y numero son int: si envían "abc", FastAPI responde 422 SOLO, sin código nuestro.
    try:
        return VersiculoOut.desde(biblia.obtener(libro, capitulo, numero))
    except VersiculoNoEncontrado as error:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail=str(error)) from error


@app.get("/capitulos/{libro}/{capitulo}", response_model=list[VersiculoOut], tags=["Lectura"])
def ver_capitulo(libro: str, capitulo: int, biblia: BibliaDep):
    try:
        return [VersiculoOut.desde(v) for v in biblia.capitulo(libro, capitulo)]
    except VersiculoNoEncontrado as error:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail=str(error)) from error


@app.get("/buscar", response_model=list[VersiculoOut], tags=["Lectura"])
def buscar(biblia: BibliaDep,
           q: Annotated[str, Query(min_length=3, description="Palabra a buscar")],
           limite: Annotated[int, Query(ge=1, le=100)] = 20):
    # Los PARÁMETROS DE CONSULTA se declaran como argumentos. min_length/ge/le se validan solos.
    return [VersiculoOut.desde(v) for v in biblia.buscar(q)[:limite]]


# --- 4. RUTAS (escritura): CRUD de marcadores -----------------------------------------
def _a_out(m) -> MarcadorOut:
    datos = m.a_dict()
    return MarcadorOut(tipo=datos["tipo"], referencia=m.versiculo.referencia, nota=datos.get("nota"))


@app.get("/marcadores", response_model=list[MarcadorOut], tags=["Marcadores"])
def listar_marcadores(biblia: BibliaDep, ruta: RutaDep):
    return [_a_out(m) for m in almacenamiento.cargar_marcadores(biblia, ruta)]


@app.post("/marcadores", response_model=MarcadorOut, status_code=status.HTTP_201_CREATED, tags=["Marcadores"])
def crear_marcador(datos: MarcadorIn, biblia: BibliaDep, ruta: RutaDep):
    try:
        versiculo = biblia.obtener(datos.libro, datos.capitulo, datos.numero)
    except VersiculoNoEncontrado as error:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail=str(error)) from error
    if datos.tipo == "nota" and not datos.nota:
        raise HTTPException(422, detail="Una nota necesita texto en 'nota'.")

    coleccion = almacenamiento.cargar_marcadores(biblia, ruta)
    marcador = Nota(versiculo, datos.nota) if datos.tipo == "nota" else Favorito(versiculo)
    if not coleccion.agregar(marcador):
        raise HTTPException(status.HTTP_409_CONFLICT, detail="Ese marcador ya existe.")   # 409 = conflicto
    almacenamiento.guardar_marcadores(coleccion, ruta)
    return _a_out(marcador)


@app.delete("/marcadores/{libro}/{capitulo}/{numero}", status_code=status.HTTP_204_NO_CONTENT, tags=["Marcadores"])
def borrar_marcadores(libro: str, capitulo: int, numero: int, biblia: BibliaDep, ruta: RutaDep):
    actuales = list(almacenamiento.cargar_marcadores(biblia, ruta))
    quedan = ColeccionMarcadores()
    borrados = 0
    for m in actuales:
        if m.versiculo.clave == (libro, capitulo, numero):
            borrados += 1
        else:
            quedan.agregar(m)
    if not borrados:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="No había marcadores en ese versículo.")
    almacenamiento.guardar_marcadores(quedan, ruta)


@app.exception_handler(BibliaError)
def manejar_error_de_biblia(request, error: BibliaError):
    """Cualquier BibliaError sin manejar se convierte en un 400 con JSON (en vez de un 500)."""
    from fastapi.responses import JSONResponse
    return JSONResponse(status_code=400, content={"detail": str(error)})
