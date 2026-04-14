def normalizar(texto):
    texto = texto.lower()

    reemplazos = {
        "quiero que": "",
        "podrías": "",
        "por favor": "",
        "dime": "mostrar",
        "imprime": "mostrar"
    }

    for clave, valor in reemplazos.items():
        texto = texto.replace(clave, valor)

    return texto.strip()