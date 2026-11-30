# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 09 — Programación Orientada a Objetos
# ARCHIVO: datos_muestra.py
# Los DATOS del programa (la mini-Biblia), separados de la lógica.
# =============================================================================
#
# Un MÓDULO es simplemente un archivo .py. Otro archivo puede usar lo que
# define con `import`. Separar los datos de la lógica permite, por ejemplo,
# reemplazar esta mini-Biblia por una base de datos real (Etapa 16) sin tocar
# el resto del programa.
# =============================================================================

NOMBRE_APP = "Mi Biblia en Python"
VERSION_APP = 9

BIBLIA = {
    "Génesis": {
        1: {
            1: "En el principio creó Dios los cielos y la tierra.",
            2: "Y la tierra estaba desordenada y vacía, y las tinieblas estaban sobre la faz "
               "del abismo, y el Espíritu de Dios se movía sobre la faz de las aguas.",
        },
    },
    "Salmos": {
        23: {
            1: "Jehová es mi pastor; nada me faltará.",
            2: "En lugares de delicados pastos me hará descansar; Junto a aguas de reposo me pastoreará.",
            3: "Confortará mi alma; Me guiará por sendas de justicia por amor de su nombre.",
            4: "Aunque ande en valle de sombra de muerte, No temeré mal alguno, "
               "porque tú estarás conmigo; Tu vara y tu cayado me infundirán aliento.",
        },
        119: {105: "Lámpara es a mis pies tu palabra, Y lumbrera a mi camino."},
    },
    "Proverbios": {
        3: {5: "Fíate de Jehová de todo tu corazón, Y no te apoyes en tu propia prudencia."},
    },
    "Juan": {
        1: {1: "En el principio era el Verbo, y el Verbo era con Dios, y el Verbo era Dios."},
        3: {16: "Porque de tal manera amó Dios al mundo, que ha dado a su Hijo unigénito, "
                "para que todo aquel que en él cree, no se pierda, mas tenga vida eterna."},
        11: {35: "Jesús lloró."},
        14: {6: "Jesús le dijo: Yo soy el camino, y la verdad, y la vida; "
                "nadie viene al Padre, sino por mí."},
    },
    "Filipenses": {
        4: {13: "Todo lo puedo en Cristo que me fortalece."},
    },
}
