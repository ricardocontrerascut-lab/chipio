def traducir(texto):

    diccionario = {
        "show": "mostrar",
        "print": "mostrar",
        "save": "guardar",
        "repeat": "repetir"
    }

    for eng, esp in diccionario.items():
        texto = texto.replace(eng, esp)

    return texto